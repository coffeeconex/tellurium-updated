"""Flow-chart drawing in the SFA scandium-deck style: rounded boxes, stage colours, arrows, loss pills, legends, flags."""
import os
from lxml import etree
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptlib import q, A

NAVY, INK, GREY = "0A386A", "212745", "595959"
MAT_FILL = "E3ECF7"         # material or product
LINE = "5F6B7D"
# stage palette (fill, border) as in the scandium route pages
STAGE = {
    "feed": ("F5ECE3", "8B5E3C"),        # feedstock
    "host": ("E6EAF0", "5B6B7F"),        # host processing
    "recovery": ("DCEBF8", "2E75B6"),    # tellurium recovery
    "purify": ("ECE5F4", "7B4FA0"),      # purification
    "product": ("E3F1E5", "2E8B57"),     # product
    "convert": ("FBEADB", "C96F1F"),     # conversion / fabrication
    "market": (NAVY, NAVY),              # end market
}
STAGE_LABEL = [("feed", "Feedstock"), ("host", "Host processing"), ("recovery", "Te recovery"), ("purify", "Purification"),
               ("product", "Product"), ("convert", "Conversion"), ("market", "End market")]
FLAG_DIR = os.path.join(os.path.dirname(__file__), "flags")


def _text(sh, paras, size=8, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, margin=0.04):
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    first = True
    for para in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        runs = para if isinstance(para, list) else [(para, {})]
        for t, st in runs:
            r = p.add_run(); r.text = t
            f = r.font; f.name = "Roboto"; f.size = Pt(st.get("size", size)); f.bold = st.get("bold", False); f.italic = st.get("italic", False)
            f.color.rgb = RGBColor.from_string(st.get("color", color))


def box(slide, x, y, w, h, title, detail=None, kind="process", size=8, name=None, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE):
    """kind: process (navy, white text) | material (light blue) | pilot (dashed outline) | loss (pill) | plain | stage:<key>."""
    shp = MSO_SHAPE.ROUNDED_RECTANGLE
    sh = slide.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    try:
        sh.adjustments[0] = 0.12 if kind != "loss" else 0.5
    except IndexError:
        pass
    sh.shadow.inherit = False
    tcol, dcol = INK, GREY
    if kind == "process":
        fill, border = NAVY, NAVY; tcol = dcol = "FFFFFF"
    elif kind == "material":
        fill, border = MAT_FILL, MAT_FILL
    elif kind == "pilot":
        fill, border = "FFFFFF", LINE
    elif kind == "loss":
        fill, border = "FFFFFF", LINE; dcol = GREY
    elif kind == "plain":
        fill, border = "FFFFFF", LINE
    elif kind.startswith("stage:"):
        fill, border = STAGE[kind.split(":")[1]]
        if kind.endswith("market"):
            tcol = dcol = "FFFFFF"
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    sh.line.color.rgb = RGBColor.from_string(border); sh.line.width = Pt(1.0 if kind.startswith("stage:") else 0.75)
    if kind == "pilot":
        sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    paras = []
    if title:
        paras.append([(title, {"bold": kind != "loss", "color": tcol, "italic": kind == "loss", "size": size})])
    if detail:
        for dl in (detail if isinstance(detail, list) else [detail]):
            paras.append([(dl, {"color": dcol, "size": size - 1, "italic": kind.startswith("stage:") or kind == "loss"})])
    _text(sh, paras, size=size, align=align, anchor=anchor)
    if name:
        sh.name = name
    return sh


def arrow(slide, x1, y1, x2, y2, dashed=False, elbow=False, color=LINE, width=1.0, label=None, label_pos=None, head=True, name=None):
    c = slide.shapes.add_connector(MSO_CONNECTOR.ELBOW if elbow else MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = RGBColor.from_string(color); c.line.width = Pt(width)
    if dashed:
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    if head:
        ln = c.line._get_or_add_ln()
        te = etree.SubElement(ln, q(A, "tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
    if name:
        c.name = name
    if label:
        lx, ly = label_pos or ((x1 + x2) / 2 - 0.45, (y1 + y2) / 2 - 0.2)
        tb = slide.shapes.add_textbox(Inches(lx), Inches(ly), Inches(0.9), Inches(0.18))
        _text(tb, [[(label, {"size": 6.5, "color": GREY})]], size=6.5, anchor=MSO_ANCHOR.MIDDLE)
    return c


def bar(slide, x, y, w, h, text, fill="D9DEE6", color=INK, bold=True, size=8):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill); sh.line.fill.background(); sh.shadow.inherit = False
    _text(sh, [[(text, {"bold": bold, "color": color, "size": size})]], size=size)
    return sh


def num(slide, x, y, n, d=0.22, fill=NAVY):
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill); sh.line.fill.background(); sh.shadow.inherit = False
    _text(sh, [[(str(n), {"bold": True, "color": "FFFFFF", "size": 8})]], margin=0)
    return sh


def badge(slide, x, y, text, w=0.42, h=0.16, fill="FFFFFF", border=LINE, color=INK):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.5
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    sh.line.color.rgb = RGBColor.from_string(border); sh.line.width = Pt(0.5); sh.shadow.inherit = False
    _text(sh, [[(text, {"bold": True, "size": 6, "color": color})]], margin=0)
    return sh


def legend(slide, x, y, items, gap=0.25):
    """items: (kind, label) with kind in process|material|pilot|loss|recycle|stage:<key>."""
    cx = x
    for kind, lab in items:
        if kind == "recycle":
            arrow(slide, cx, y + 0.08, cx + 0.35, y + 0.08, color=NAVY, head=False)
            cx += 0.42
        else:
            box(slide, cx, y, 0.28 if kind != "loss" else 0.32, 0.16, "", kind=kind)
            cx += 0.36 if kind != "loss" else 0.4
        tb = slide.shapes.add_textbox(Inches(cx), Inches(y - 0.03), Inches(2.2), Inches(0.22))
        tb.text_frame.word_wrap = False
        _text(tb, [[(lab, {"size": 7.5, "color": INK})]], align=PP_ALIGN.LEFT, margin=0)
        tb.text_frame.auto_size = None
        cx += 0.07 * len(lab) * 0.85 + gap


def stage_legend(slide, x, y, keys=None):
    cx = x
    for k, lab in STAGE_LABEL:
        if keys and k not in keys:
            continue
        sq = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx), Inches(y + 0.02), Inches(0.13), Inches(0.13))
        sq.fill.solid(); sq.fill.fore_color.rgb = RGBColor.from_string(STAGE[k][1]); sq.line.fill.background(); sq.shadow.inherit = False
        tb = slide.shapes.add_textbox(Inches(cx + 0.17), Inches(y - 0.03), Inches(1.4), Inches(0.22))
        _text(tb, [[(lab, {"size": 7.5})]], align=PP_ALIGN.LEFT, margin=0)
        cx += 0.17 + 0.062 * len(lab) + 0.25


def stage_flow(slide, x, y, w, steps, h=1.05, gap=0.32, badges=None, numbers=True, labels=None, size=8.5):
    """Left-to-right route of stage-coloured boxes. steps: (stage, title, detail). labels: text on each arrow."""
    n = len(steps)
    bw = (w - gap * (n - 1)) / n
    out = []
    for i, (stg, title, detail) in enumerate(steps):
        bx = x + i * (bw + gap)
        b = box(slide, bx, y, bw, h, title, detail, kind=f"stage:{stg}", size=size, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
        b.text_frame.margin_left = b.text_frame.margin_right = Inches(0.08); b.text_frame.margin_top = Inches(0.1)
        out.append(b)
        if badges and badges[i]:
            badge(slide, bx + bw - 0.5, y + 0.06, badges[i])
        if numbers:
            num(slide, bx + bw - 0.13, y - 0.1, i + 1, d=0.22)
        if i < n - 1:
            arrow(slide, bx + bw + 0.02, y + h / 2, bx + bw + gap - 0.02, y + h / 2, color=LINE,
                  label=(labels[i] if labels else None), label_pos=(bx + bw - 0.2, y + h / 2 - 0.24) if labels else None)
    return out


# ---------------- flags ----------------
ISO = {"United States": "us", "US": "us", "China": "cn", "Korea": "kr", "Republic of Korea": "kr", "South Korea": "kr", "Japan": "jp",
       "Russia": "ru", "Sweden": "se", "Canada": "ca", "Uzbekistan": "uz", "Bulgaria": "bg", "South Africa": "za", "India": "in",
       "Indonesia": "id", "Chile": "cl", "Australia": "au", "Belgium": "be", "Germany": "de", "Philippines": "ph", "Malaysia": "my",
       "Vietnam": "vn", "Peru": "pe", "Mexico": "mx", "Poland": "pl", "Spain": "es", "Finland": "fi", "Kazakhstan": "kz",
       "United Kingdom": "gb", "European Union": "eu", "UK": "gb", "EU": "eu"}


def flag(slide, iso, x, y, h=0.15):
    path = os.path.join(FLAG_DIR, f"{iso}.png")
    if not os.path.exists(path):
        return None
    pic = slide.shapes.add_picture(path, Inches(x), Inches(y), height=Inches(h))
    pic.line.color.rgb = RGBColor.from_string("D0D0D0"); pic.line.width = Pt(0.25)
    pic.name = f"Flag {iso.upper()}"
    return pic


def title_flags(slide, countries, x_right=12.85, y=0.33):
    """Flag pill at the top right of a slide: [flag flag  Country / Country]."""
    isos = [ISO[c] for c in countries if c in ISO]
    label = " · ".join(countries)
    w = 0.28 * len(isos) + 0.07 * len(label) + 0.3
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x_right - w), Inches(y), Inches(w), Inches(0.3))
    pill.adjustments[0] = 0.5
    pill.fill.solid(); pill.fill.fore_color.rgb = RGBColor.from_string("EEF2F7"); pill.line.fill.background(); pill.shadow.inherit = False
    pill.name = "Country pill"
    for i, iso in enumerate(isos):
        flag(slide, iso, x_right - w + 0.12 + 0.28 * i, y + 0.075, h=0.15)
    tb = slide.shapes.add_textbox(Inches(x_right - w + 0.12 + 0.28 * len(isos)), Inches(y + 0.02), Inches(w - 0.2 - 0.28 * len(isos)), Inches(0.26))
    _text(tb, [[(label, {"bold": True, "size": 9, "color": NAVY})]], align=PP_ALIGN.LEFT, margin=0)
    return pill


def table_flags(slide, gf, col, row_isos, size=0.13, indent=0.27):
    """Put a flag at the left of each cell in `col`; row_isos: {row_index: [iso, ...]}. Indents the cell text."""
    tbl = gf.table
    x0 = Emu(gf.left).inches + sum(Emu(tbl.columns[j].width).inches for j in range(col))
    ys = [Emu(gf.top).inches]
    for r in tbl.rows:
        ys.append(ys[-1] + Emu(r.height).inches)
    for row, isos in row_isos.items():
        isos = [i for i in isos if i]
        if not isos:
            continue
        cell = tbl.cell(row, col)
        cell.margin_left = Inches(0.06 + indent * len(isos))
        rh = ys[row + 1] - ys[row]
        for k, iso in enumerate(isos):
            flag(slide, iso, x0 + 0.06 + indent * k, ys[row] + (rh - size) / 2, h=size)


def isos_in(text):
    """Find country isos named in a text, in order."""
    out = []
    for name, iso in sorted(ISO.items(), key=lambda t: -len(t[0])):
        if name in ("US", "UK", "EU"):
            continue
        if name in text and iso not in out:
            out.append((text.index(name), iso))
    res = []
    for _, iso in sorted(set(out)):
        if iso not in res:
            res.append(iso)
    return res


REGION = {"North America": ["us", "ca"], "Europe": ["eu"], "European Union": ["eu"], "Americas": ["us", "ca", "cl"]}


def isos_for_cell(text):
    t = text.strip()
    if not t:
        return []
    for k, v in REGION.items():
        if t.startswith(k):
            return v
    if t.startswith("US ") and "US" in ISO:
        return ["us"]
    toks = [x.strip() for x in t.replace(" and ", ",").replace("/", ",").split(",")]
    if all(x in ISO for x in toks if x):
        return [ISO[x] for x in toks if x][:4]
    return isos_in(t)[:3]


FLAG_HEADERS = {"Country", "Jurisdiction", "Region", "Deposit", "Case", "Producer or country"}


def flag_tables(slide):
    """Add flags to every table column whose header is a country-type heading."""
    for sh in list(slide.shapes):
        if not sh.has_table:
            continue
        tbl = sh.table
        for hr in (0, 1):
            if hr >= len(tbl.rows):
                continue
            for j in range(len(tbl.columns)):
                if tbl.cell(hr, j).text.strip() in FLAG_HEADERS:
                    head = tbl.cell(hr, j).text.strip()
                    def get(t):
                        if head == "Case":
                            import re as _re
                            m = _re.search(r"\(([^)]*)\)", t)
                            return isos_for_cell(m.group(1)) if m else []
                        return isos_for_cell(t)
                    rows = {i: get(tbl.cell(i, j).text) for i in range(hr + 1, len(tbl.rows))}
                    table_flags(slide, sh, j, {i: v for i, v in rows.items() if v})
