"""Clone template slides inside one presentation, giving every copy its own chart parts."""
import copy
from lxml import etree
from pptx.parts.chart import ChartPart
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"


def _copy_chart(prs, old):
    pkg = prs.part.package
    root = etree.fromstring(old.blob)
    for ext in root.findall("{%s}externalData" % C_NS):
        root.remove(ext)
    blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    new = ChartPart.load(pkg.next_partname(ChartPart.partname_template), old.content_type, pkg, blob)
    wb = None
    for rel in old.rels.values():
        if rel.reltype == RT.PACKAGE:
            wb = rel.target_part.blob
    if wb:
        new.chart_workbook.update_from_xlsx_blob(wb)
    return new


def clone_slide(prs, src):
    """Append a copy of slide `src` (same layout) with independent charts; returns the new slide."""
    new = prs.slides.add_slide(src.slide_layout)
    tree = new.shapes._spTree
    for el in list(tree):
        if el.tag.endswith("}sp") or el.tag.endswith("}grpSp") or el.tag.endswith("}graphicFrame") or el.tag.endswith("}pic") or el.tag.endswith("}cxnSp"):
            tree.remove(el)
    rid_map = {}
    for rid, rel in src.part.rels.items():
        if rel.reltype in (RT.NOTES_SLIDE, RT.SLIDE_LAYOUT):
            continue
        if rel.is_external:
            rid_map[rid] = new.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
        elif rel.reltype == RT.CHART:
            rid_map[rid] = new.part.relate_to(_copy_chart(prs, rel.target_part), RT.CHART)
        else:
            rid_map[rid] = new.part.relate_to(rel.target_part, rel.reltype)
    for el in src.shapes._spTree:
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"):
            continue
        e = copy.deepcopy(el)
        for node in e.iter():
            for attr in list(node.attrib):
                if attr.startswith("{%s}" % R_NS) and node.attrib[attr] in rid_map:
                    node.attrib[attr] = rid_map[node.attrib[attr]]
        tree.append(e)
    return new


def drop_original(prs, n_original):
    lst = prs.slides._sldIdLst
    for sid in list(lst)[:n_original]:
        prs.part.drop_rel(sid.rId)
        lst.remove(sid)
