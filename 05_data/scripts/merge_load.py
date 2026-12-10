"""Validate staged WP inputs and build clean tables and the workbook."""
import argparse
from collections import defaultdict
import csv
import math
from pathlib import Path
import re

from openpyxl import load_workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from model_checks import add_live_scenarios, cohorts, conversions, scenario_inputs

TABS = dict(sources="Sources", gaps="Gap_Log", observations="Observations",
            demand="Demand", mines="Mines", refineries="Refineries", supply="Supply_Buildup",
            prices="Prices", participants="Participants", policy="Policy", assumptions="Assumptions",
            coverage="Coverage", case_studies="Case_Studies", technology="Technology",
            opportunity_scores="Opportunity_Evidence", relationships="Relationships",
            cohorts="Cohorts", retirements="Retirements", conversions="Conversion_Steps",
            scenario_levers="Scenario_Inputs", scenario_links="Scenario_Links")
EXTRA = {
    "demand": "demand_id match_key qualification access page_ref gap_id",
    "supply": "flow_id stage count_in_balance product_form purity qualification access match_key feed_origin page_ref gap_id",
    "prices": "value_type page_ref gap_id",
    "coverage": "year scenario side coverage_status source_ids gap_id notes",
    "case_studies": "case parameter low base high unit value_type basis source_ids",
    "technology": "technology developer maturity te_relevance source_ids",
    "opportunity_scores": "opportunity criterion weight score rationale source_ids",
    "relationships": "relationship_id supplier buyer product agreement binding volume_t qualification evidence_date source_ids notes",
    "cohorts": "cohort_id scenario install_year region installed_gw te_t_per_gw value_type source_ids page_ref gap_id notes",
    "retirements": "cohort_id year scenario retired_gw collection_fraction recovery_fraction value_type source_ids page_ref gap_id notes",
    "conversions": "year scenario flow_id step from_stage to_stage input_t output_t loss_t diverted_t count_in_balance value_type source_ids page_ref gap_id notes",
    "scenario_levers": "lever_id parameter baseline trial unit value_type source_ids page_ref gap_id notes",
    "scenario_links": "lever_id year scenario side row_id",
}
KEYS = {
    "sources": ("source_id",), "gaps": ("gap_id",), "observations": ("obs_id",),
    "mines": ("asset_id",), "refineries": ("refinery_id",), "participants": ("company_id",),
    "policy": ("jurisdiction", "instrument", "date"),
    "coverage": ("year", "scenario", "side"), "case_studies": ("case", "parameter"),
    "technology": ("technology", "developer"), "relationships": ("relationship_id",),
    "opportunity_scores": ("opportunity", "criterion"), "assumptions": ("assumption_id",),
    "cohorts": ("cohort_id",),
    "retirements": ("cohort_id", "year", "scenario"),
    "conversions": ("year", "scenario", "flow_id", "step"),
    "scenario_levers": ("lever_id",),
    "scenario_links": ("lever_id", "year", "scenario", "side", "row_id"),
}
REQUIRED = {
    "cohorts": ("scenario", "install_year", "region"),
    "conversions": ("from_stage", "to_stage", "count_in_balance"),
    "scenario_levers": ("parameter", "unit"),
    "coverage": ("coverage_status",),
}
FRACTIONS = {"collection_fraction", "recovery_fraction"}
NONNEGATIVE = FRACTIONS | {"te_t", "output_t", "installed_gw", "te_t_per_gw", "retired_gw",
                            "input_t", "loss_t", "diverted_t", "baseline", "trial"}
NUMBERS = set("""year output_year te_output_year te_production_year value_low value_high price te_t
intensity_value driver_value capacity_t output_t te_grade_ppm resource_mt contained_te_t te_production_t
ore_capacity_mtpa cu_refining_capacity_kt cu_cathode_output_kt anode_slime_t te_in_slime_pct te_capacity_t
te_output_t est_te_volume_t low base high weight score volume_t install_year step
installed_gw te_t_per_gw retired_gw collection_fraction recovery_fraction input_t loss_t diverted_t
baseline trial""".split())
CODES = {
    "confidence": "A B C D", "value_type": "reported derived estimate assumption illustrative",
    "coverage_status": "complete partial unknown", "side": "demand supply",
    "count_in_balance": "yes no", "te_basis": "contained gross",
    "stage": "RES ORE CON SLM TRC ERC INT REF HPT SEC",
    "qualification": "eligible ineligible unknown",
    "access": "merchant captive restricted unknown",
    "probability_class": "operating committed probable possible speculative",
    "supply_source": "mine_primary cu_refinery_existing cu_refinery_new_circuit other_byproduct tailings_waste recycling_new_scrap recycling_eol other",
    "impact": "high medium low",
    "price_type": "quote annual_average customs_unit_value filing_reference forecast_low forecast_base forecast_high",
}
BALANCE = ("year scenario demand_t supply_t balance_t balance_status demand_coverage supply_coverage "
           "demand_subtotal_t supply_subtotal_t captive_supply_t merchant_demand_t merchant_supply_t").split()
# Coverage (SC-07): totals are published for complete AND partial coverage; balance_status says which.
# Partial totals are lower bounds of the identified market and must be labelled as such in every exhibit.
# Merchant view (SC-06): captive supply (access = captive) is removed from both sides, so merchant_balance
# equals balance_t by construction; the views differ in market size and supply shares, not in tightness.
ELIGIBILITY = "year scenario match_key demand_t supply_t difference_t status".split()


def headers(book):
    result = {}
    for layout, tab in TABS.items():
        fields = [c.value for c in book[tab][4] if c.value] if tab in book else []
        result[layout] = fields + [f for f in EXTRA.get(layout, "").split() if f not in fields]
    return result


def number(value):
    number_value = float(value)
    if not math.isfinite(number_value):
        raise ValueError("expected a finite number")
    return int(number_value) if number_value.is_integer() else number_value


def read(path, fields, layout):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        names = reader.fieldnames or []
        if not names:
            return
        if len(set(names)) != len(names) or set(names) - set(fields):
            raise ValueError(f"{path}: duplicate or unexpected headers: {names}")
        for line, raw in enumerate(reader, 2):
            where = f"{path}:{line}"
            if None in raw or None in raw.values():
                raise ValueError(f"{where}: wrong column count")
            if not any(v.strip() for v in raw.values()):
                continue
            row = {field: raw.get(field, "").strip() for field in fields}
            for field, value in row.items():
                if not value:
                    continue
                if field in NUMBERS or (field == "value" and layout == "observations"):
                    try:
                        row[field] = number(value)
                        if field.endswith("year") and not isinstance(row[field], int):
                            raise ValueError("expected an integer calendar year")
                        if field in NONNEGATIVE and row[field] < 0:
                            raise ValueError("expected a nonnegative value")
                        if field in FRACTIONS and row[field] > 1:
                            raise ValueError("expected a fraction from 0 to 1")
                        if field == "step" and (not isinstance(row[field], int) or row[field] < 1):
                            raise ValueError("expected a positive integer step")
                    except ValueError as exc:
                        raise ValueError(f"{where}: {field}={value!r}: {exc}") from exc
                if (field in CODES and value not in CODES[field].split()
                        or field in {"from_stage", "to_stage"} and value not in CODES["stage"].split()):
                    raise ValueError(f"{where}: invalid {field}={value!r}")
                if field == "scenario" and not re.fullmatch(r"actual|low|base|high|stress_[a-z0-9_]+", value):
                    raise ValueError(f"{where}: invalid scenario {value!r}")
            required = KEYS.get(layout, ()) + REQUIRED.get(layout, ())
            for field in required:
                if row[field] == "":
                    raise ValueError(f"{where}: missing key {field}")
            yield row, where


def packages(root):
    versions = {}
    for folder in sorted((root / "04_research").glob("WP*")):
        match = re.fullmatch(r"(WP\d+[a-z]?)(?:_.+)?", folder.name)
        if not folder.is_dir() or not match:
            continue
        wp = match[1]
        suffix = re.search(r"_v(\d+)$", folder.name)
        version = int(suffix[1]) if suffix else 1
        previous = versions.get(wp)
        if previous and previous[0] == version:
            raise ValueError(f"Ambiguous {wp} version {version}: {previous[1]} and {folder}")
        if not previous or version > previous[0]:
            versions[wp] = version, folder
    return sorted(versions.items(), key=lambda entry: (int(re.search(r"\d+", entry[0])[0]), entry[0]))


def collect(root, fields):
    entries = defaultdict(list)
    register = root / "03_sources/source_register.csv"
    if register.exists():
        entries["sources"].extend(read(register, fields["sources"], "sources"))
    for wp, (_, folder) in packages(root):
        for path in sorted(folder.glob(f"{wp}_*.csv")):
            layout = path.stem[len(wp) + 1:]
            if layout not in fields:
                raise ValueError(f"{path}: undocumented layout")
            extra = "assumption applies low base high basis_source_ids".split() if layout == "assumptions" else []
            legacy = False
            if layout == "assumptions":
                with path.open(encoding="utf-8-sig", newline="") as stream:
                    columns = next(csv.reader(stream), [])
                legacy = "assumption" in columns and "assumption_id" not in columns
            if legacy:
                for i, (old, where) in enumerate(read(path, [f for f in fields[layout] if f != "assumption_id"] + extra, layout + "_legacy"), 1):
                    for scenario in ("low", "base", "high"):
                        if old[scenario] != "":
                            row = {field: old.get(field, "") for field in fields[layout]}
                            row.update(assumption_id=f"A{wp[2:]}-{i:02d}-{scenario}", wp=wp, category=old["applies"],
                                       parameter=old["assumption"], scenario=scenario, value=old[scenario],
                                       source_ids=old["basis_source_ids"], basis=old["notes"])
                            entries[layout].append((row, where))
            else:
                entries[layout].extend(read(path, fields[layout], layout))
    return entries


def merge(layout, entries):
    key_fields = KEYS.get(layout)
    if not key_fields:
        return [row for row, _ in entries]
    records = {}
    for row, origin in entries:
        key = tuple(row[field] for field in key_fields)
        previous = records.get(key)
        if previous and row != previous[0]:
            prior, prior_origin = previous
            prior_wp = Path(prior_origin).parent.name.split("_")[0]
            wp = Path(origin).parent.name.split("_")[0]
            amend = (layout == "refineries" and (prior_wp, wp) == ("WP4a", "WP4b")
                     or layout in ("refineries", "mines") and wp == "WP8" and prior_wp != wp  # WP8 gap-fill status updates (SC-09)
                     or layout == "participants" and wp == "WP7" and prior_wp != wp
                     or layout == "gaps" and wp != prior_wp)  # a later WP may update any earlier gap (status, workaround)
            if not amend:
                raise ValueError(f"{layout}: conflicting key {key} in {prior_origin} and {origin}")
            if not (layout == "participants" and wp == "WP7"):  # WP7 owns the company register (model_contract.md): its rows replace earlier ones whole
                row = {field: value if value != "" else prior[field] for field, value in row.items()}
        records[key] = row, origin
    return [row for row, _ in records.values()]


def validate_refs(entries, data):
    sources = {r["source_id"] for r in data["sources"]}
    gaps = {r["gap_id"] for r in data["gaps"]}
    for layout, records in entries.items():
        for row, origin in records:
            refs = {s.strip() for s in row.get("source_ids", "").split(";") if s.strip()}
            if refs - sources:
                raise ValueError(f"{origin}: unresolved source IDs {sorted(refs - sources)}")
            gap = row.get("gap_id")
            if gap and layout != "gaps" and gap not in gaps:
                raise ValueError(f"{origin}: unresolved gap ID {gap}")


def build_balance(entries, coverage):
    groups = defaultdict(list)
    keys = set()
    seen = set()
    for side, rows in entries.items():
        for row, origin in rows:
            if not Path(origin).name.startswith("WP8_"):
                continue
            year, scenario = row["year"], row["scenario"]
            if not year or not scenario:
                raise ValueError(f"{origin}: model rows require a year and scenario")
            keys.add((year, scenario))
            metric = "te_t" if side == "demand" else "output_t"
            identity = row["demand_id" if side == "demand" else "flow_id"]
            if side == "supply" and row["count_in_balance"] != "yes":
                if row[metric] != "" and not row["count_in_balance"]:
                    raise ValueError(f"{origin}: specify count_in_balance for numeric supply")
                continue
            key = year, scenario, side, identity
            if not identity or key in seen:
                raise ValueError(f"{origin}: missing or duplicate counted model ID {key}")
            seen.add(key)
            if side == "supply" and row["stage"] not in {"REF", "HPT", "SEC"}:
                raise ValueError(f"{origin}: counted supply needs a saleable REF, HPT or SEC boundary")
            if row["value_type"] == "illustrative":
                raise ValueError(f"{origin}: illustrative values cannot enter model totals")
            if row[metric] != "" and not (row["value_type"] and row["source_ids"]):
                raise ValueError(f"{origin}: numeric model rows need value_type and source_ids")
            if row["match_key"] and (row["match_key"] == "__unclassified__" or not (
                row["product_form"] and row["purity"] and row["qualification"] == "eligible"
                and row["access"] in {"merchant", "captive"}
            )):
                raise ValueError(f"{origin}: matching needs eligible product, purity and market access")
            groups[year, scenario, side].append((row["match_key"], row[metric], row.get("access", "")))
    coverage_by_cell = {}
    for row in coverage:
        cell = row["year"], row["scenario"], row["side"]
        status = row["coverage_status"] or "unknown"
        if status == "complete" and not (row["source_ids"] and row["notes"]):
            raise ValueError(f"{cell}: complete coverage requires evidence and a reconciliation note")
        coverage_by_cell[cell] = status
        keys.add(cell[:2])
    keys.update((year, "actual") for year in range(2010, 2026))
    keys.update((year, scenario) for year in range(2026, 2036) for scenario in ("low", "base", "high"))
    balance, eligibility = [], []
    for year, scenario in sorted(keys):
        result = dict(year=year, scenario=scenario)
        matched = defaultdict(lambda: defaultdict(list))
        for side in ("demand", "supply"):
            cell = year, scenario, side
            records = groups[cell]
            available = [value for _, value, _ in records if value != ""]
            status = coverage_by_cell.get(cell, "partial" if available else "unknown")
            if status == "complete" and (not records or len(available) != len(records)):
                status = "partial" if available else "unknown"
            elif status == "partial" and not available:
                status = "unknown"
            subtotal = sum(available) if available else None
            result[f"{side}_t"] = subtotal if status in ("complete", "partial") else None
            result[f"{side}_subtotal_t"] = subtotal
            result[f"{side}_coverage"] = status
            for match, value, _ in records:
                matched[match or "__unclassified__"][side].append(value)
        supply, demand = result["supply_t"], result["demand_t"]
        result["balance_t"] = supply - demand if supply is not None and demand is not None else None
        statuses = {result["demand_coverage"], result["supply_coverage"]}
        result["balance_status"] = ("complete" if statuses == {"complete"} else
                                    "unknown" if "unknown" in statuses else "partial")
        captive = [v for _, v, access in groups[year, scenario, "supply"] if access == "captive" and v != ""]
        captive_t = sum(captive) if captive else 0
        result["captive_supply_t"] = captive_t if supply is not None else None
        result["merchant_demand_t"] = demand - captive_t if demand is not None else None
        result["merchant_supply_t"] = supply - captive_t if supply is not None else None
        balance.append(result)
        for match, sides in sorted(matched.items()):
            values = {}
            for side in ("demand", "supply"):
                known = [v for v in sides[side] if v != ""]
                values[side] = sum(known) if known else None
            comparable = (match != "__unclassified__" and
                          all(values[side] is not None and "" not in sides[side] for side in values))
            eligibility.append(dict(year=year, scenario=scenario, match_key=match,
                                    demand_t=values["demand"], supply_t=values["supply"],
                                    difference_t=values["supply"] - values["demand"] if comparable else None,
                                    status="unclassified" if match == "__unclassified__" else
                                    "documented_allocation" if comparable else "incomplete_allocation"))
    return balance, eligibility


def write_sheet(book, title, cols, rows, description="", reset=False):
    if reset and title in book:
        index = book.index(book[title])
        del book[title]
        book.create_sheet(title, index)
    sheet = book[title] if title in book else book.create_sheet(title)
    if description:
        sheet["A1"] = title
        sheet["A2"] = description
    sheet["A1"].font = Font(bold=True, size=15, color="183450")
    if sheet.max_row >= 4:
        sheet.delete_rows(4, sheet.max_row - 3)
    for j, field in enumerate(cols, 1):
        head = sheet.cell(4, j, field)
        head.fill = PatternFill("solid", fgColor="183450")
        head.font = Font(color="FFFFFF", bold=True)
        head.alignment = Alignment(wrap_text=True)
        sheet.column_dimensions[get_column_letter(j)].width = min(32, max(13, len(field) + 2))
    sheet.row_dimensions[4].height = 30
    for i, row in enumerate(rows, 5):
        for j, field in enumerate(cols, 1):
            value = row.get(field)
            if value not in ("", None):
                cell = sheet.cell(i, j, value)
                if isinstance(value, str):
                    cell.data_type = "s"
    sheet.freeze_panes = "C5"
    sheet.auto_filter.ref = f"A4:{get_column_letter(len(cols))}{max(4, len(rows) + 4)}"
    return sheet


def add_charts(book, balance):
    if "Exhibits" in book:
        del book["Exhibits"]
    sheet = book.create_sheet("Exhibits")
    sheet.append(["Annual balances · complete and partial coverage (see Balance.balance_status; partial = identified market only)"])
    for index, scenario in enumerate(("actual", "low", "base", "high")):
        first = sheet.max_row + 2
        sheet.cell(first, 1, "Year")
        sheet.cell(first, 2, "Supply")
        sheet.cell(first, 3, "Demand")
        rows = [r for r in balance if r["scenario"] == scenario]
        for row in rows:
            sheet.append([row["year"], row["supply_t"], row["demand_t"]])
        if not any(r["supply_t"] is not None or r["demand_t"] is not None for r in rows):
            sheet.cell(first, 5, f"{scenario}: complete data unavailable")
            continue
        chart = LineChart()
        chart.title = f"{scenario.title()} annual market series"
        chart.y_axis.title = "t contained Te"
        chart.display_blanks = "gap"
        chart.add_data(Reference(sheet, min_col=2, max_col=3, min_row=first, max_row=sheet.max_row), titles_from_data=True)
        chart.set_categories(Reference(sheet, min_col=1, min_row=first + 1, max_row=sheet.max_row))
        sheet.add_chart(chart, f"E{2 + 16 * index}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("template", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    if not args.validate_only and (not args.output or args.output.resolve() == args.template.resolve()):
        parser.error("provide a separate generated workbook path")
    try:
        book = load_workbook(args.template)
        fields = headers(book)
        entries = collect(args.root, fields)
        data = {layout: merge(layout, entries[layout]) for layout in TABS}
        validate_refs(entries, data)
        model_entries = {side: entries[side] for side in ("demand", "supply")}
        balance, eligible = build_balance(model_entries, data["coverage"])
        cohort_results = cohorts(data["cohorts"], data["retirements"])
        model_supply = {(r["year"], r["scenario"], r["flow_id"]): r for r, origin in entries["supply"]
                        if Path(origin).name.startswith("WP8_") and r["count_in_balance"] == "yes"}
        conversion_results = conversions(data["conversions"], model_supply)
        model_rows, links = scenario_inputs(data["scenario_levers"], data["scenario_links"], model_entries)
        for row in conversion_results:
            if "unreconciled" in (row["step_status"], row["link_status"], row["saleable_link_status"]):
                print(f"Review conversion residual: {row['year']} {row['scenario']} {row['flow_id']} step {row['step']}")
    except ValueError as exc:
        parser.exit(1, f"Validation error: {exc}\n")
    print(f"Validated {sum(map(len, data.values()))} staged rows")
    print("Balances: " + ", ".join(f"{k} {sum(r['balance_status'] == k and r['balance_t'] is not None for r in balance)}"
                                  for k in ("complete", "partial")) + f" of {len(balance)} year-scenario cells")
    if args.validate_only:
        return
    for layout, tab in TABS.items():
        write_sheet(book, tab, fields[layout], data[layout])
    write_sheet(book, "Balance", BALANCE, balance,
                "balance_status: complete = full coverage; partial = identified market only (lower bound, label in every exhibit); unknown = blank. Merchant columns remove captive supply from both sides (SC-06).", reset=True)
    write_sheet(book, "Eligibility", ELIGIBILITY, eligible,
                "Documented allocation by product, specification and access. Blank differences indicate incomplete allocation.", reset=True)
    cohort_fields = fields["retirements"] + ["installed_gw", "contained_te_t", "potentially_recovered_t", "status"]
    conversion_fields = fields["conversions"] + ["residual_t", "link_residual_t", "step_status",
                                                  "link_status", "saleable_link_status"]
    write_sheet(book, "Cohort_Check", cohort_fields, cohort_results,
                "Recovered material is a technical estimate. Marketable external supply requires separate evidence.", reset=True)
    write_sheet(book, "Conversion_Check", conversion_fields, conversion_results,
                "Residuals in contained Te tonnes. Incomplete inputs suppress the residual.", reset=True)
    add_live_scenarios(book, write_sheet, data["scenario_levers"], model_rows, links, balance)
    add_charts(book, balance)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temp = args.output.with_name(args.output.stem + ".tmp.xlsx")
    book.save(temp)
    temp.replace(args.output)
    clean = args.root / "05_data/clean"
    clean.mkdir(parents=True, exist_ok=True)
    data.update(balance=balance, eligibility=eligible,
                cohort_check=cohort_results, conversion_check=conversion_results)
    fields.update(balance=BALANCE, eligibility=ELIGIBILITY,
                  cohort_check=cohort_fields, conversion_check=conversion_fields)
    for layout, rows in data.items():
        path = clean / f"{layout}.csv"
        temp = path.with_suffix(".tmp")
        with temp.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fields[layout])
            writer.writeheader()
            writer.writerows(rows)
        temp.replace(path)


if __name__ == "__main__":
    main()
