"""Helpers for building the tellurium deck from the SFA template (python-pptx + lxml)."""
import copy
from lxml import etree
from pptx.chart.data import CategoryChartData

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
q = lambda ns, tag: "{%s}%s" % (ns, tag)


def keep_slides(prs, keep):
    """Keep template slides (1-based numbers) in the given order; drop the rest."""
    lst = prs.slides._sldIdLst
    ids = list(lst)
    chosen = [ids[i - 1] for i in keep]
    for sid in ids:
        if sid not in chosen:
            prs.part.drop_rel(sid.rId)
            lst.remove(sid)
    for sid in chosen:
        lst.remove(sid)
        lst.append(sid)


def shape(slide, name):
    for sh in slide.shapes:
        if sh.name == name:
            return sh
    raise KeyError(name)


def delete(sh):
    sh._element.getparent().remove(sh._element)


def _runs_of(item):
    if isinstance(item, str):
        return [(item, None)]
    return item


def set_paras(sh, paras, tmpl_idx=None):
    """Replace the text of a shape. Each para is a string or a list of (text, bold) runs.
    The i-th template paragraph (or the last one) supplies paragraph and run formatting."""
    tb = sh.text_frame._txBody
    ps = tb.findall(q(A, "p"))
    for p in ps:
        tb.remove(p)
    for i, item in enumerate(paras):
        tmpl = ps[min(tmpl_idx[i] if tmpl_idx else i, len(ps) - 1)]
        p = copy.deepcopy(tmpl)
        runs = p.findall(q(A, "r"))
        rpr = runs[0].find(q(A, "rPr")) if runs else None
        rpr_bold = None
        for r in runs:
            x = r.find(q(A, "rPr"))
            if x is not None and x.get("b") == "1":
                rpr_bold = x
        # keep paragraph properties and leading line breaks only
        keep_br = []
        for child in list(p):
            if child.tag == q(A, "pPr"):
                continue
            if child.tag == q(A, "br") and not keep_br and child is list(p)[1 if p.find(q(A, "pPr")) is not None else 0]:
                keep_br.append(child)
                continue
            if child.tag == q(A, "endParaRPr"):
                continue
            p.remove(child)
        end = p.find(q(A, "endParaRPr"))
        for text, bold in _runs_of(item):
            parts = text.split("\n")
            for k, part in enumerate(parts):
                if k:
                    br = etree.SubElement(p, q(A, "br"))
                    if rpr is not None:
                        br.append(copy.deepcopy(rpr))
                    if end is not None:
                        p.remove(br); end.addprevious(br)
                r = etree.Element(q(A, "r"))
                base = rpr_bold if (bold and rpr_bold is not None) else rpr
                if base is not None:
                    nr = copy.deepcopy(base)
                    if bold is True:
                        nr.set("b", "1")
                    elif bold is False:
                        nr.set("b", "0")
                    r.append(nr)
                elif bold:
                    nr = etree.SubElement(r, q(A, "rPr")); nr.set("b", "1")
                t = etree.SubElement(r, q(A, "t"))
                t.text = part
                if end is not None:
                    end.addprevious(r)
                else:
                    p.append(r)
        tb.append(p)


def drop_series(chart, names):
    """Remove series (by their literal tx value) before replace_data, so counts match."""
    cs = chart._chartSpace
    for ser in cs.iter(q(C, "ser")):
        v = ser.find(".//" + q(C, "tx") + "//" + q(C, "v"))
        if v is not None and v.text in names:
            ser.getparent().remove(ser)


def replace_chart(chart, categories, series, number_format="#,##0"):
    cd = CategoryChartData(number_format=number_format)
    cd.categories = categories
    for name, values in series:
        cd.add_series(name, values)
    chart.replace_data(cd)


def set_cell(cell, text, bold=None):
    """Replace a table cell's text keeping its first run's formatting."""
    tb = cell.text_frame._txBody
    ps = tb.findall(q(A, "p"))
    p = ps[0]
    for extra in ps[1:]:
        tb.remove(extra)
    runs = p.findall(q(A, "r"))
    rpr = copy.deepcopy(runs[0].find(q(A, "rPr"))) if runs and runs[0].find(q(A, "rPr")) is not None else None
    for child in list(p):
        if child.tag not in (q(A, "pPr"), q(A, "endParaRPr")):
            p.remove(child)
    end = p.find(q(A, "endParaRPr"))
    if str(text) == "":
        if end is None and rpr is not None:
            end = etree.SubElement(p, q(A, "endParaRPr")); end.set("lang", "en-GB")
            if rpr.get("sz"): end.set("sz", rpr.get("sz"))
        return
    for k, part in enumerate(str(text).split("\n")):
        if k:
            br = etree.Element(q(A, "br"))
            (end.addprevious(br) if end is not None else p.append(br))
        r = etree.Element(q(A, "r"))
        if rpr is not None:
            nr = copy.deepcopy(rpr)
            if bold is not None:
                nr.set("b", "1" if bold else "0")
            r.append(nr)
        t = etree.SubElement(r, q(A, "t")); t.text = part
        (end.addprevious(r) if end is not None else p.append(r))


def delete_table_rows(table, keep_n):
    tbl = table._tbl
    rows = tbl.findall(q(A, "tr"))
    for tr in rows[keep_n:]:
        tbl.remove(tr)


def duplicate_table_row(table, src_index, n_copies):
    tbl = table._tbl
    rows = tbl.findall(q(A, "tr"))
    src = rows[src_index]
    for _ in range(n_copies):
        src.addnext(copy.deepcopy(src))


def auto_axis(chart):
    """Remove fixed min/max/major unit on value axes so the chart rescales to new data."""
    for ax in chart._chartSpace.iter(q(C, "valAx")):
        sc = ax.find(q(C, "scaling"))
        for tag in ("max", "min"):
            e = sc.find(q(C, tag))
            if e is not None:
                sc.remove(e)
        mu = ax.find(q(C, "majorUnit"))
        if mu is not None:
            ax.remove(mu)


def uniform_bars(chart, rgb_hex, number_format="#,##0"):
    """One fill colour for every bar (drop per-point overrides) and whole-number labels."""
    for ser in chart._chartSpace.iter(q(C, "ser")):
        for dpt in ser.findall(q(C, "dPt")):
            ser.remove(dpt)
    for pl in chart.plots:
        for s in pl.series:
            s.format.fill.solid()
            from pptx.dml.color import RGBColor
            s.format.fill.fore_color.rgb = RGBColor.from_string(rgb_hex)
        if pl.has_data_labels:
            pl.data_labels.number_format = number_format
            pl.data_labels.number_format_is_linked = False


def label_format(chart, code='#,##0'):
    """Set number format on every data-label block in the chart."""
    for dl in chart._chartSpace.iter(q(C, "dLbls")):
        nf = dl.find(q(C, "numFmt"))
        if nf is None:
            nf = etree.Element(q(C, "numFmt"))
            dl.insert(0, nf)
        nf.set("formatCode", code); nf.set("sourceLinked", "0")
    for dl in chart._chartSpace.iter(q(C, "dLbl")):
        nf = dl.find(q(C, "numFmt"))
        if nf is not None:
            nf.set("formatCode", code); nf.set("sourceLinked", "0")


def delete_graphic(slide, sh):
    """Delete a chart/graphic frame and drop its relationship so the old part is not kept."""
    rids = sh._element.xpath(".//c:chart/@r:id")
    delete(sh)
    for rid in rids:
        slide.part.drop_rel(rid)


def clean_docprops(path, title):
    """Set the document title and drop the stale slide-title list in docProps/app.xml."""
    import zipfile, re, shutil, os
    tmp = path + ".tmp"
    zin = zipfile.ZipFile(path)
    zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "docProps/app.xml":
            s = data.decode("utf-8")
            s = re.sub(r"<HeadingPairs>.*?</HeadingPairs>", "", s, flags=re.S)
            s = re.sub(r"<TitlesOfParts>.*?</TitlesOfParts>", "", s, flags=re.S)
            data = s.encode("utf-8")
        if item.filename == "docProps/core.xml":
            s = data.decode("utf-8")
            s = re.sub(r"<dc:title>.*?</dc:title>", f"<dc:title>{title}</dc:title>", s, flags=re.S)
            data = s.encode("utf-8")
        if item.filename.startswith("ppt/slideLayouts/") and item.filename.endswith(".xml"):
            data = data.replace("Prepared in confidence for Hydro".encode(), "Prepared by SFA (Oxford)".encode()).replace("Prepared in confidence for SFA (Oxford)".encode(), "Prepared by SFA (Oxford)".encode())
        zout.writestr(item, data)
    zout.close(); zin.close()
    shutil.move(tmp, path)
