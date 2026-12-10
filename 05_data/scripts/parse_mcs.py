import re, csv, sys
SRC = {2010: "S8501", 2011: "S0075", 2012: "S0072", 2013: "S0073", 2014: "S0074", 2015: "S0011", 2016: "S0010",
       2017: "S0009", 2018: "S8502", 2019: "S0071", 2020: "S0008", 2021: "S0007", 2022: "S0006", 2023: "S0005",
       2024: "S0004", 2025: "S0003", 2026: "S0001"}
# footnote digits that pdftotext glued to values, verified by eye against the PDFs
FIX = {(2019, "World total (rounded)"): ["470", "440"], (2022, "World total (rounded)"): ["562", "580"],
       (2023, "Sweden"): ["41", "40"], (2024, "World total (rounded)"): ["584", "640"],
       (2025, "World total (rounded)"): ["944", "980"], (2026, "World total (rounded)"): ["981", "1,000"],
       (2024, "Uzbekistan"): ["3", "3"], (2024, "Sweden"): ["33", "25"], (2025, "Canada"): ["27", "27"], (2025, "Japan"): ["65", "70"], (2025, "Russia"): ["73", "70"], (2025, "South Africa"): ["4", "4"], (2025, "Uzbekistan"): ["13", "13"], (2026, "Sweden (concentrate)"): ["46", "48"]}
out = []
for ed in range(2010, 2027):
    f = f"{sys.argv[1]}/{'msc' if ed == 2026 else 'mcs'}{ed}.txt"
    lines = open(f).read().splitlines()
    i0 = next(i for i, l in enumerate(lines) if re.search(r"World [Rr]efinery [Pp]roduction", l))
    block = []
    for l in lines[i0 + 1:]:
        if re.search(r"World [Rr]esources", l): break
        block.append(l)
    yrs = None
    for i, l in enumerate(block):
        m = re.findall(r"\b(20\d\d)e?\b", l)
        if len(m) >= 2 and yrs is None:
            yrs = [int(m[0]), int(m[1])]; continue
        lab = re.match(r"\s*([A-Z][A-Za-z ()]+?)(\d*)\s{2,}", l)
        if not yrs or not lab: continue
        label = lab.group(1).strip()
        if label.startswith(("Refinery", "World Refinery")): continue
        key = (ed, label)
        if key in FIX: vals = FIX[key]
        else:
            rest = l[lab.end():]
            toks = re.findall(r"e?(\d[\d,]*|W|NA|—)", rest)
            if len(toks) < 2 and i + 1 < len(block):
                toks = re.findall(r"e?(\d[\d,]*|W|NA|—)", rest + " " + block[i + 1])
                toks = toks[-2:] if len(toks) >= 2 else toks
            vals = toks[:2]
        for y, v in zip(yrs, vals):
            out.append(dict(edition=ed, source_id=SRC[ed], country=label, year=y, value=v.replace(",", "")))
w = csv.DictWriter(open(sys.argv[2], "w", newline=""), fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
print(len(out))
