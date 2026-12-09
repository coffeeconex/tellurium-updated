"""Evidence-backed cohort, conversion and live sensitivity calculations."""
from collections import defaultdict
from math import isclose
from pathlib import Path

from openpyxl.styles import Font
from openpyxl.worksheet.datavalidation import DataValidation


def near(left, right):
    return isclose(left, right, rel_tol=1e-8, abs_tol=1e-8)


def known(*values):
    return all(value != "" for value in values)


def require_evidence(row, columns, label):
    if any(row[col] != "" for col in columns) and not (
        row["source_ids"] and row["value_type"] and row["value_type"] != "illustrative"
    ):
        raise ValueError(f"{label}: numeric inputs require source IDs and a non-illustrative value type")


def cohorts(installed, retirements):
    by_id = {row["cohort_id"]: row for row in installed}
    remaining = {}
    result = []
    for row in installed:
        require_evidence(row, ("installed_gw", "te_t_per_gw"), row["cohort_id"])
    for row in sorted(retirements, key=lambda r: (r["scenario"], r["cohort_id"], r["year"])):
        cohort_id, year, scenario = (row[k] for k in ("cohort_id", "year", "scenario"))
        cohort = by_id.get(cohort_id)
        label = f"{scenario}/{cohort_id}/{year}"
        require_evidence(row, ("retired_gw", "collection_fraction", "recovery_fraction"), label)
        if cohort and (year < cohort["install_year"] or cohort["scenario"] not in {"actual", scenario}):
            raise ValueError(f"{label}: incompatible install year or scenario")
        gw = cohort["installed_gw"] if cohort else ""
        intensity = cohort["te_t_per_gw"] if cohort else ""
        retired, collect, recover = (row[k] for k in ("retired_gw", "collection_fraction", "recovery_fraction"))
        key = scenario, cohort_id
        cumulative, incomplete = remaining.get(key, (0, False))
        cumulative += retired if retired != "" else 0
        remaining[key] = cumulative, incomplete or retired == ""
        if gw != "" and cumulative > gw and not near(cumulative, gw):
            raise ValueError(f"{label}: known cumulative retirements exceed installed GW")
        contained = retired * intensity if known(retired, intensity) else None
        recovered = contained * collect * recover if contained is not None and known(collect, recover) else None
        status = "missing_cohort" if not cohort else "partial" if (
            recovered is None or gw == "" or remaining[key][1]
        ) else "reconciled"
        result.append(dict(**row, installed_gw=gw, contained_te_t=contained,
                           potentially_recovered_t=recovered, status=status))
    return result


def conversions(steps, model_supply):
    prior = {}
    counted_steps = set()
    results = []
    for row in sorted(steps, key=lambda r: (r["year"], r["scenario"], r["flow_id"], r["step"])):
        key = tuple(row[k] for k in ("year", "scenario", "flow_id"))
        label = f"{key}, step {row['step']}"
        require_evidence(row, ("input_t", "output_t", "loss_t", "diverted_t"), label)
        incoming, outgoing, loss, diverted = (row[k] for k in ("input_t", "output_t", "loss_t", "diverted_t"))
        residual = incoming - outgoing - loss - diverted if known(incoming, outgoing, loss, diverted) else None
        if residual is not None and near(residual, 0):
            residual = 0
        previous = prior.get(key)
        link_status, link_residual = "opening", None
        if previous:
            if known(incoming, previous["output_t"]):
                link_residual = previous["output_t"] - incoming
                if near(link_residual, 0):
                    link_residual = 0
            link_status = "linked" if (
                previous["step"] + 1 == row["step"] and previous["to_stage"] == row["from_stage"]
                and link_residual == 0
            ) else "incomplete" if (
                previous["step"] + 1 == row["step"] and previous["to_stage"] == row["from_stage"]
                and link_residual is None
            ) else "unreconciled"
        elif row["step"] != 1:
            link_status = "incomplete"
        prior[key] = row
        saleable = "not_counted"
        if row["count_in_balance"] == "yes":
            if key in counted_steps:
                raise ValueError(f"{label}: more than one counted conversion step")
            counted_steps.add(key)
            claim = model_supply.get(key, {})
            model_value = claim.get("output_t", "")
            saleable = "incomplete" if not known(model_value, outgoing) else (
                "linked" if near(model_value, outgoing) and claim["stage"] == row["to_stage"] else "unreconciled"
            )
        results.append(dict(**row, residual_t=residual, link_residual_t=link_residual,
                            step_status="incomplete" if residual is None else "reconciled" if residual == 0 else "unreconciled",
                            link_status=link_status, saleable_link_status=saleable))
    return results


def scenario_inputs(levers, links, entries):
    by_id = {row["lever_id"]: row for row in levers}
    by_target = defaultdict(list)
    rows = {}
    for side, records in entries.items():
        for row, origin in records:
            if not Path(origin).name.startswith("WP8_") or row["scenario"] == "actual":
                continue
            if side == "supply" and row["count_in_balance"] != "yes":
                continue
            identity = row["demand_id"] if side == "demand" else row["flow_id"]
            key = row["year"], row["scenario"], side, identity
            rows[key] = row["te_t" if side == "demand" else "output_t"]
    for lever in levers:
        require_evidence(lever, ("baseline", "trial"), lever["lever_id"])
        if lever["baseline"] != "" and lever["baseline"] <= 0:
            raise ValueError(f"{lever['lever_id']}: ratio baseline must be positive")
    for link in links:
        key = tuple(link[k] for k in ("year", "scenario", "side", "row_id"))
        if link["lever_id"] not in by_id or key not in rows:
            raise ValueError(f"Scenario link has unknown lever or model row: {link['lever_id']}, {key}")
        by_target[key].append(link["lever_id"])
    return rows, by_target


def add_live_scenarios(book, write_sheet, levers, model_rows, links, balance):
    positions = {row["lever_id"]: pos for pos, row in enumerate(levers, 5)}
    validated = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True)
    validated.showErrorMessage = True
    validated.error = "Enter a nonnegative trial value or leave it blank."
    book["Scenario_Inputs"].add_data_validation(validated)
    if levers:
        validated.add(f"D5:D{len(levers) + 4}")
    detail_fields = "year scenario side row_id baseline_t changed_t lever_ids".split()
    detail = write_sheet(book, "Scenario_Rows", detail_fields, [],
                         "Formula view. Baseline quantities come from staged model rows.", reset=True)
    ranges = defaultdict(list)
    for pos, (key, baseline) in enumerate(sorted(model_rows.items()), 5):
        ids = links[key]
        for col, value in enumerate((*key, baseline, None, ", ".join(ids)), 1):
            if value not in (None, ""):
                cell = detail.cell(pos, col, value)
                if isinstance(value, str):
                    cell.data_type = "s"
        refs = [(f"Scenario_Inputs!C{positions[i]}", f"Scenario_Inputs!D{positions[i]}") for i in ids]
        invalid = [f"OR(COUNT({c},{d})<2,{c}<=0,{d}<0)" for c, d in refs]
        factors = "".join(f"*({d}/{c})" for c, d in refs)
        condition = ",".join([f"NOT(ISNUMBER(E{pos}))", *invalid])
        detail.cell(pos, 6, f'=IF(OR({condition}),"",E{pos}{factors})')
        ranges[key[:3]].append(f"Scenario_Rows!F{pos}")
    if model_rows:
        detail.auto_filter.ref = f"A4:G{len(model_rows) + 4}"
    fields = "year scenario demand_t supply_t balance_t staged_balance_t change_t".split()
    cases = [r for r in balance if r["scenario"] != "actual"]
    sheet = write_sheet(book, "Live_Scenarios", fields,
                        [dict(year=r["year"], scenario=r["scenario"], staged_balance_t=r["balance_t"]) for r in cases],
                        "Edit trial inputs in Scenario_Inputs. This is a sensitivity view of the staged market balance.", reset=True)
    for pos, result in enumerate(cases, 5):
        for col, side in ((3, "demand"), (4, "supply")):
            refs = ranges[result["year"], result["scenario"], side]
            if result[f"{side}_coverage"] not in ("complete", "partial") or not refs:
                continue
            first, last = refs[0], refs[-1].split("!")[1]
            span = f"{first}:{last}"
            sheet.cell(pos, col, f'=IF(COUNT({span})=0,"",SUM({span}))')  # partial coverage: identified rows only (SC-07)
        sheet.cell(pos, 5, f'=IF(COUNT(C{pos}:D{pos})=2,D{pos}-C{pos},"")')
        sheet.cell(pos, 7, f'=IF(COUNT(E{pos}:F{pos})=2,E{pos}-F{pos},"")')
    for row in book["Scenario_Inputs"].iter_rows(min_row=5, max_row=max(5, len(levers)+4), min_col=4, max_col=4):
        row[0].font = Font(color="215A9A")
