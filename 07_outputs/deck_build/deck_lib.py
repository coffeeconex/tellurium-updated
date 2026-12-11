"""Slide builders for the tellurium report, cloned from the SFA template (SFA_Tellurium.pptx)."""
import copy
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData, XyChartData, BubbleChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_TICK_LABEL_POSITION
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from clone import clone_slide, drop_original
from pptlib import *

NAVY, INK = "0A386A", "212745"
PALETTE = ["D62D20", "E0A100", "1565C0", "7FB3E6", "2E9E5B", "6B7280", "7B4FA0", "C9CED6"]
GREY_LINE = "D9D9D9"
TEMPLATE = "../sfa_template.pptx"


TITLE_FLAGS = {
    "Kankberg": ["Sweden"], "Korea Zinc evidence": ["Korea"], "Why USGS leaves Korea out": ["Korea"], "Korea sensitivity": ["Korea"],
    "United States": ["United States"], "China by producer": ["China"], "China's share": ["China"], "China's exports": ["China"],
    "China outlook": ["China"], "Approved Chinese capacity": ["China"], "Chinese export controls": ["China"], "Chinese producers": ["China"],
    "US incentives": ["United States"], "The chain outside China": ["United States", "Canada"], "A refining hub": ["United States", "Canada"],
    "Case 1: Manyar": ["Indonesia"], "Case 2: Kennecott": ["United States"], "Case 3: Daye": ["China"], "Case 4: PRM Chile": ["Chile"],
    "First Solar profile": ["United States"], "First Solar milestones": ["United States"], "Boliden (Kankberg) profile": ["Sweden"],
    "Boliden (Kankberg) milestones": ["Sweden"], "Korea Zinc profile": ["Korea"], "Korea Zinc milestones": ["Korea"],
    "5N Plus profile": ["Canada"], "5N Plus milestones": ["Canada"], "Jiangxi Copper profile": ["China"], "Jiangxi Copper milestones": ["China"],
}


class Deck:
    def __init__(self):
        self.prs = Presentation(TEMPLATE)
        self.T = list(self.prs.slides)
        self.n0 = len(self.T)
        self.index = []          # (kind, title) per output slide, for contents pages
        self.dividers = []       # (slide, items) whose page numbers are filled at the end

    def clone(self, tnum, kind="content", title=""):
        s = clone_slide(self.prs, self.T[tnum - 1])
        self.index.append((kind, title))
        return s

    def page_of(self, title, kind=None):
        for i, (k, t) in enumerate(self.index, 1):
            if t == title and (kind is None or k == kind):
                return i
        return None

    def save(self, path):
        for m in self.prs.slide_masters:
          for lay in m.slide_layouts:
            for sh in lay.shapes:
                if sh.has_text_frame and "Prepared in confidence" in sh.text_frame.text:
                    sh.width = Inches(3.15)
        drop_original(self.prs, self.n0)
        for entry in self.dividers:
            div, items = entry[0], entry[1]
            kind = entry[2] if len(entry) > 2 else None
            for i, (label, target) in enumerate(items, 1):
                p = self.page_of(target, kind) if target else None
                for nm in (f"Chapter item page {i}", f"Chapter item {i} page"):
                    try:
                        set_paras(shape(div, nm), [str(p) if p else ""])
                    except KeyError:
                        pass
        import flow
        for (kind, title), slide in zip(self.index, self.prs.slides):
            if title in TITLE_FLAGS:
                flow.title_flags(slide, TITLE_FLAGS[title])
            flow.flag_tables(slide)
        for slide in self.prs.slides:
            if slide.has_notes_slide:
                slide.notes_slide.notes_text_frame.text = ""
        self.prs.save(path)
        clean_docprops(path, "High-Level Market Document: Tellurium")


# ---------------- text helpers ----------------
def add_text(slide, x, y, w, h, paras, size=10, color=INK, bold=False, italic=False, align=None, name=None, anchor=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02); tf.margin_top = tf.margin_bottom = Inches(0.02)
    if anchor:
        tf.vertical_anchor = anchor
    first = True
    for para in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        runs = [(para, None)] if isinstance(para, str) else para
        for text, b in runs:
            r = p.add_run(); r.text = text
            f = r.font; f.size = Pt(size); f.name = "Roboto"; f.color.rgb = RGBColor.from_string(color)
            f.bold = bold if b is None else b; f.italic = italic
        if align:
            p.alignment = align
        p.space_after = Pt(3)
    return tb


def add_box(slide, x, y, w, h, fill="EEF2F7", line=None, name=None):
    from pptx.enum.shapes import MSO_SHAPE
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line:
        sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(0.75)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if name:
        sh.name = name
    return sh


def add_badge(slide, x, y, text, size=0.24, fill=NAVY):
    from pptx.enum.shapes import MSO_SHAPE
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(size), Inches(size))
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill); sh.line.fill.background(); sh.shadow.inherit = False
    tf = sh.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = str(text); r.font.size = Pt(9); r.font.bold = True; r.font.name = "Roboto"; r.font.color.rgb = RGBColor(255, 255, 255)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return sh


# ---------------- tables ----------------
def add_table(slide, x, y, col_w, rows, size=8, header=True, bold_rows=(), italic_rows=(), shade_rows=(), align_right_from=1, name=None, row_h=0.22, center_cols=()):
    nr, nc = len(rows), len(col_w)
    gf = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(sum(col_w)), Inches(row_h * nr))
    if name:
        gf.name = name
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for a in ("firstRow", "bandRow"):
        tblPr.set(a, "0")
    sid = tblPr.find(q(A, "tableStyleId"))
    if sid is None:
        sid = etree.SubElement(tblPr, q(A, "tableStyleId"))
    sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # No Style, No Grid
    for j, w in enumerate(col_w):
        tbl.columns[j].width = Inches(w)
    for i, row in enumerate(rows):
        tbl.rows[i].height = Inches(row_h)
        for j in range(nc):
            v = row[j] if j < len(row) else ""
            cell = tbl.cell(i, j)
            cell.margin_left = cell.margin_right = Inches(0.04); cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            if v is None or str(v) == "":
                e = etree.SubElement(p._p, q(A, "endParaRPr")); e.set("lang", "en-GB"); e.set("sz", str(int(size * 100)))
                if (header and i == 0) or i in shade_rows:
                    cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string("E6EEF7" if i in shade_rows else "FFFFFF")
                else:
                    cell.fill.background()
                _cell_border(cell, bottom=("000000" if header and i == 0 else GREY_LINE), w=12700 if header and i == 0 else 6350)
                continue
            r = p.add_run(); r.text = str(v)
            f = r.font; f.size = Pt(size); f.name = "Roboto"; f.color.rgb = RGBColor.from_string(INK)
            f.bold = (header and i == 0) or i in bold_rows
            f.italic = i in italic_rows
            if j in center_cols:
                p.alignment = PP_ALIGN.CENTER
            elif j >= align_right_from and (_numeric(v) or (i == 0 and any(_numeric(rw[j]) for rw in rows[1:] if j < len(rw)))):
                p.alignment = PP_ALIGN.RIGHT
            if (header and i == 0) or i in shade_rows:
                cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string("E6EEF7" if i in shade_rows else "FFFFFF")
            else:
                cell.fill.background()
            _cell_border(cell, bottom=("000000" if header and i == 0 else GREY_LINE), w=12700 if header and i == 0 else 6350)
    return gf


def _numeric(v):
    s = str(v).replace(",", "").replace("+", "").replace("−", "-").replace("%", "").replace("–", "").strip()
    try:
        float(s); return True
    except ValueError:
        return s == "" and False


def _cell_border(cell, bottom, w=6350):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        e = tcPr.find(q(A, tag))
        if e is not None:
            tcPr.remove(e)
    for tag, col, width in (("lnL", None, 0), ("lnR", None, 0), ("lnT", None, 0), ("lnB", bottom, w)):
        ln = etree.SubElement(tcPr, q(A, tag)); ln.set("w", str(width))
        if col:
            sf = etree.SubElement(ln, q(A, "solidFill")); c = etree.SubElement(sf, q(A, "srgbClr")); c.set("val", col)
        else:
            etree.SubElement(ln, q(A, "noFill"))
    # schema order: borders must precede fill
    fills = [e for e in tcPr if e.tag in (q(A, "solidFill"), q(A, "noFill"))]
    for f in fills:
        tcPr.remove(f); tcPr.append(f)


# ---------------- charts ----------------
def add_chart(slide, kind, x, y, w, h, categories, series, colors=None, labels=False, fmt="#,##0", legend=True,
              legend_pos=XL_LEGEND_POSITION.TOP, gap=60, overlap=None, line_styles=None, name=None, font_size=8,
              label_pos=None, axis_max=None, axis_min=None, smooth=False, axis_fmt=None):
    """kind: bar|barstack|col|colstack|line|area|areastack|pie|doughnut. series: [(name, values)]."""
    T = {"bar": XL_CHART_TYPE.BAR_CLUSTERED, "barstack": XL_CHART_TYPE.BAR_STACKED, "col": XL_CHART_TYPE.COLUMN_CLUSTERED,
         "colstack": XL_CHART_TYPE.COLUMN_STACKED, "line": XL_CHART_TYPE.LINE, "area": XL_CHART_TYPE.AREA,
         "areastack": XL_CHART_TYPE.AREA_STACKED, "pie": XL_CHART_TYPE.PIE, "doughnut": XL_CHART_TYPE.DOUGHNUT}[kind]
    cd = CategoryChartData(number_format=fmt)
    cd.categories = categories
    for n, v in series:
        cd.add_series(n, v)
    gf = slide.shapes.add_chart(T, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    if name:
        gf.name = name
    ch = gf.chart
    ch.has_title = False
    ch.font.size = Pt(font_size); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor.from_string("404040")
    ch.has_legend = legend and len(series) > 1 or (legend and kind in ("pie", "doughnut"))
    if ch.has_legend:
        ch.legend.position = legend_pos; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(font_size)
    colors = colors or PALETTE
    pl = ch.plots[0]
    if kind in ("bar", "barstack", "col", "colstack"):
        pl.gap_width = gap
        if overlap is not None:
            pl.overlap = overlap
        elif "stack" in kind:
            pl.overlap = 100
    if kind in ("pie", "doughnut"):
        for i, pt in enumerate(pl.series[0].points):
            pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(colors[i % len(colors)])
    else:
        for i, s in enumerate(pl.series):
            col = RGBColor.from_string(colors[i % len(colors)])
            if kind == "line":
                s.format.line.color.rgb = col; s.format.line.width = Pt(1.75); s.smooth = smooth
                s.marker.style = None
                from pptx.enum.chart import XL_MARKER_STYLE
                s.marker.style = XL_MARKER_STYLE.NONE
                if line_styles and line_styles[i]:
                    from pptx.enum.dml import MSO_LINE_DASH_STYLE
                    s.format.line.dash_style = {"dash": MSO_LINE_DASH_STYLE.DASH, "dot": MSO_LINE_DASH_STYLE.ROUND_DOT}[line_styles[i]]
            else:
                s.format.fill.solid(); s.format.fill.fore_color.rgb = col
                s.format.line.fill.background()
    if kind not in ("pie", "doughnut"):
        va = ch.value_axis
        va.has_major_gridlines = True
        va.major_gridlines.format.line.color.rgb = RGBColor.from_string("E3E3E3"); va.major_gridlines.format.line.width = Pt(0.5)
        va.format.line.fill.background()
        va.tick_labels.font.size = Pt(font_size); va.tick_labels.number_format = fmt.replace('" t"', ""); va.tick_labels.number_format_is_linked = False
        if axis_max is not None:
            va.maximum_scale = axis_max
        if axis_min is not None:
            va.minimum_scale = axis_min
        ca = ch.category_axis
        ca.format.line.color.rgb = RGBColor.from_string("BFBFBF"); ca.tick_labels.font.size = Pt(font_size)
        ca.has_major_gridlines = False
        from pptx.enum.chart import XL_TICK_MARK
        ca.major_tick_mark = XL_TICK_MARK.NONE; va.major_tick_mark = XL_TICK_MARK.NONE
        if any(v is not None and v < 0 for _, vals in series for v in vals):
            ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    if kind in ("bar", "barstack"):
        ch.category_axis.reverse_order = True
        if labels:
            ch.value_axis.visible = False
            ch.value_axis.has_major_gridlines = False
    if labels:
        pl.has_data_labels = True
        dl = pl.data_labels; dl.font.size = Pt(font_size); dl.number_format = fmt; dl.number_format_is_linked = False
        if label_pos:
            dl.position = label_pos
        if kind in ("pie", "doughnut"):
            dl.show_value = False; dl.show_percentage = True; dl.number_format = "0%"
            dl.font.color.rgb = RGBColor(255, 255, 255); dl.font.bold = True
        elif "stack" in kind:
            for i, sr in enumerate(pl.series):
                c = colors[i % len(colors)]
                lum = 0.299 * int(c[0:2], 16) + 0.587 * int(c[2:4], 16) + 0.114 * int(c[4:6], 16)
                sr.data_labels.show_value = True
                sr.data_labels.font.size = Pt(font_size)
                sr.data_labels.number_format = fmt; sr.data_labels.number_format_is_linked = False
                sr.data_labels.font.color.rgb = RGBColor(255, 255, 255) if lum < 140 else RGBColor.from_string("212745")
    if axis_fmt and kind not in ("pie", "doughnut"):
        ch.value_axis.tick_labels.number_format = axis_fmt
    return gf


# ---------------- slide types ----------------
def _common(s, title, sub, bullets, source):
    for nm in ("Title 1", "Title 7"):
        try:
            shape(s, nm).width = Inches(9.57)
        except KeyError:
            pass
    if len(sub) > 78:
        print(f"  WARN subtitle {len(sub)} chars: {sub}")
    set_paras(shape(s, "Title 1"), [title])
    set_paras(shape(s, "Text Placeholder 2"), [sub])
    if bullets is not None:
        set_paras(shape(s, "Text Placeholder 5"), bullets)
    try:
        src_sh = shape(s, "Text Placeholder 3")
    except KeyError:
        src_sh = shape(s, "Text Placeholder 4")
    set_paras(src_sh, [[("Source", True), (": " + source, False)]])


def canvas(deck, title, sub, bullets, source, note=None, chart_title=None, unit=None):
    """Sidebar slide (template 45) cleared to placeholders + chart title, unit and note text boxes."""
    s = deck.clone(45, "content", title)
    for sh in list(s.shapes):
        if sh.is_placeholder or sh.name in ("Chart title", "Slide note", "Axis unit"):
            continue
        if sh.has_chart:
            delete_graphic(s, sh)
        else:
            delete(sh)
    _common(s, title, sub, bullets, source)
    for nm, val in (("Chart title", chart_title), ("Slide note", note), ("Axis unit", unit)):
        if val:
            set_paras(shape(s, nm), [val] if isinstance(val, (str, list)) and not (isinstance(val, list) and val and isinstance(val[0], list)) else val)
        else:
            delete(shape(s, nm))
    return s


def wide_canvas(deck, title, sub, source):
    """No-sidebar slide (template 18 layout) cleared to its placeholders."""
    s = deck.clone(18, "content", title)
    for sh in list(s.shapes):
        if sh.is_placeholder:
            continue
        if sh.has_chart:
            delete_graphic(s, sh)
        else:
            delete(sh)
    for sh in s.shapes:
        if sh.is_placeholder:
            idx = sh.placeholder_format.idx
            if idx == 0:
                sh.width = Inches(9.57); set_paras(sh, [title])
            elif idx == 15:
                sh.width = Inches(9.57); sh.height = Inches(0.3); set_paras(sh, [sub])
            elif idx == 18:
                set_paras(sh, [[("Source", True), (": " + source, False)]])
    return s


def divider(deck, kicker, title, sub, items, heading="In this chapter", target_kind=None):
    s = deck.clone(16, "divider", title)
    set_paras(shape(s, "Text Placeholder 2"), [kicker])
    set_paras(shape(s, "Title 1"), [title])
    set_paras(shape(s, "Text Placeholder 3"), [sub])
    delete(shape(s, "Picture 9"))
    n = len(items)
    left = (n + 1) // 2
    for i in range(1, 17):
        try:
            it, pg = shape(s, f"Chapter item {i}"), shape(s, f"Chapter item page {i}")
        except KeyError:
            continue
        if i > n:
            delete(it); delete(pg); continue
        # two columns: first half left, rest right, top-aligned
        col, row = (0, i - 1) if i <= left else (1, i - 1 - left)
        y = Inches(3.97 + 0.333 * row)
        it.left, pg.left = (Inches(2.00), Inches(5.44)) if col == 0 else (Inches(6.85), Inches(10.31))
        it.top = pg.top = y
        set_paras(it, [items[i - 1][0]])
    panel = shape(s, "Chapter panel")
    panel.height = Inches(0.72 + 0.333 * left)
    set_paras(shape(s, "Chapter panel heading"), [heading])
    deck.dividers.append((s, items, target_kind))
    return s


# ---------------- data tables (template 14: label + 2020–2035 + share column) ----------------
STYLE_ROW = {"group": 2, "item": 4, "highlight": 3, "spacer": 6, "total": -3, "sub": -2, "italic": -1}


def fmt_t(v, signed=False, dash="–"):
    if v is None or v == "" or (isinstance(v, (int, float)) and round(v) == 0 and not signed):
        return dash
    if isinstance(v, str):
        return v
    return f"{v:+,.0f}".replace("-", "−") if signed else f"{v:,.0f}"


def data_table(deck, title, sub, bullets, source, caption, unit, note, label_head, rows, share_head="Share 2035",
               years=None, hist_label="History", fc_label="Base-case forecast"):
    """rows: (style, label, values[16], share_text, signed?)"""
    s = deck.clone(14, "content", title)
    _common(s, title, sub, bullets, source)
    delete(shape(s, "Picture 8"))
    tab = shape(s, "Data table 1").table
    tbl = tab._tbl
    trs = tbl.findall(q(A, "tr"))
    protos = {k: trs[i] for k, i in STYLE_ROW.items()}
    new = [copy.deepcopy(protos[r[0]]) for r in rows]
    for tr in trs[2:]:
        tbl.remove(tr)
    for tr in new:
        tbl.append(tr)
    set_cell(tab.cell(0, 1), hist_label); set_cell(tab.cell(0, 7), fc_label)
    if years:
        for j, y in enumerate(years, 1):
            set_cell(tab.cell(1, j), y)
    set_cell(tab.cell(1, 0), label_head); set_cell(tab.cell(1, 17), share_head)
    for i, r in enumerate(rows, start=2):
        style, label, vals = r[0], r[1], r[2]
        share = r[3] if len(r) > 3 else ""
        signed = r[4] if len(r) > 4 else False
        set_cell(tab.cell(i, 0), label)
        for j in range(16):
            v = vals[j] if vals and j < len(vals) else None
            set_cell(tab.cell(i, j + 1), "" if style == "spacer" or vals is None else fmt_t(v, signed))
        set_cell(tab.cell(i, 17), share or "")
    for p in tbl.iter(q(A, "p")):
        if p.find(q(A, "endParaRPr")) is None:
            e = etree.SubElement(p, q(A, "endParaRPr")); e.set("lang", "en-GB"); e.set("sz", "800")
    gf = shape(s, "Data table 1")
    rh = min(Inches(0.25), int((Inches(4.85) - tab.rows[0].height - tab.rows[1].height) / len(rows)))
    for i, r in enumerate(rows, start=2):
        if r[0] != "spacer":
            tab.rows[i].height = rh
    gf.height = sum(r.height for r in tab.rows)
    set_paras(shape(s, "Table caption 1"), [[(caption, True), ("   " + unit, False)]])
    set_paras(shape(s, "Table note"), [note])
    assert len(rows) <= 23, f"{title}: {len(rows)} rows overrun the note"
    return s


# ---------------- composed visuals ----------------
LIGHT = "EEF2F7"


def point_labels(series, texts, size=8, color=None):
    """Write a custom data label on each point (None = leave)."""
    for j, t in enumerate(texts):
        if t is None:
            continue
        tf = series.points[j].data_label.text_frame
        tf.text = t
        for p in tf.paragraphs:
            for r in p.runs:
                r.font.size = Pt(size)
                if color:
                    r.font.color.rgb = RGBColor.from_string(color[j] if isinstance(color, list) else color)


def stat_cards(slide, x, y, w, h, items, cols=None, gap=0.15, big=22, fill=LIGHT):
    """items: (big text, label). Laid out in a row (or grid with cols)."""
    cols = cols or len(items)
    rows = (len(items) + cols - 1) // cols
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap * (rows - 1)) / rows
    for i, (b, lab) in enumerate(items):
        cx, cy = x + (i % cols) * (cw + gap), y + (i // cols) * (ch + gap)
        add_box(slide, cx, cy, cw, ch, fill=fill, name=f"Card {i + 1}")
        add_text(slide, cx + 0.12, cy + 0.1, cw - 0.24, 0.5, [b], size=big, color=NAVY, bold=True, name=f"Card value {i + 1}")
        add_text(slide, cx + 0.12, cy + 0.1 + big / 72 * 1.35, cw - 0.24, ch - 0.2 - big / 72 * 1.35, [lab], size=9, color=INK, name=f"Card label {i + 1}")


def chain(slide, x, y, w, h, steps, gap=0.3, head_h=None, fill=None, head_fill=None, stages=None, badges=None, numbers=True, timeline=False):
    """Process chain in the SFA route style: rounded, stage-coloured boxes joined by arrows.
    steps = (heading, form or Te content, players); stages = stage key per step (feed, host, recovery, purify, product, convert, market)."""
    import flow
    order = ["feed", "host", "recovery", "purify", "product", "convert", "market"]
    n = len(steps)
    if stages is None:
        stages = [order[min(6, round(i * 6 / max(1, n - 1)))] if n > 1 else "recovery" for i in range(n)]
    bw = (w - gap * (n - 1)) / n
    for i, (head, form, who) in enumerate(steps):
        bx = x + i * (bw + gap)
        kind = "material" if timeline else f"stage:{stages[i]}"
        who = who if isinstance(who, list) else [who]
        b = flow.box(slide, bx, y, bw, h, head, [form] + [w_ for w_ in who if w_], kind=kind, size=9,
                     align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
        tf = b.text_frame; tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = Inches(0.1)
        # emphasise the form line
        if len(tf.paragraphs) > 1:
            for r in tf.paragraphs[1].runs:
                r.font.bold = True; r.font.italic = False
                r.font.color.rgb = RGBColor.from_string("FFFFFF" if kind.endswith("market") else NAVY)
        b.name = f"Step {i + 1}"
        if badges and i < len(badges) and badges[i]:
            flow.badge(slide, bx + bw - 0.5, y + h - 0.24, badges[i])
        if numbers:
            flow.num(slide, bx + bw - 0.14, y - 0.1, i + 1)
        if i < n - 1:
            flow.arrow(slide, bx + bw + 0.03, y + 0.3, bx + bw + gap - 0.03, y + 0.3)