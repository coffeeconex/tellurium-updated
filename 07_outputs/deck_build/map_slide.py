"""World refinery map (template slide 58 style) drawn as native PowerPoint shapes.
Country outlines: Natural Earth 1:110m (public domain, bundled with geopandas 0.14). Robinson projection.
Site locations: city-level, approximate (sites.csv)."""
import csv, warnings
from collections import Counter
import geopandas as gpd
from pyproj import Transformer
from shapely.geometry import Polygon, MultiPolygon, box
from pptx.util import Emu, Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptlib import *
warnings.filterwarnings("ignore")

STATUS_STYLE = {  # te_recovery_status -> (fill, outline or None, legend label)
    "refined_metal": ("0A386A", None, "Refines tellurium metal"),
    "partial": ("2E75B6", None, "Partial recovery"),
    "intermediate_only": ("5B9BD5", None, "Intermediate only (Cu2Te, TeO2)"),
    "mine": ("8497B0", None, "Tellurium mine (Kankberg)"),
    "none": ("C9D3E0", "5F6B7D", "No tellurium recovery"),
    "unknown": ("FFFFFF", "5F6B7D", "Recovery status not established"),
}
SHADES = [(1, 2, "F6DFB8"), (3, 5, "F1CD9B"), (6, 15, "EBB87B"), (16, 999, "E2A05E")]
LAND0, SEA, BORDER = "FBF7E6", "D9E8F5", "BDC2BC"
NE_NAME = {"United States of America": "United States of America", "Korea Republic of": "South Korea", "Russian Federation": "Russia",
           "Russia": "Russia", "Democratic Republic of the Congo": "Dem. Rep. Congo", "DR Congo": "Dem. Rep. Congo"}


def build_map(slide, refineries, sites, region=(0.45, 1.38, 9.75, 4.41), lat_range=(-58, 80)):
    world = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
    world = world[world.name != "Antarctica"]
    tr = Transformer.from_crs("EPSG:4326", "ESRI:54030", always_xy=True)  # Robinson
    # projected frame from the lat range at the full longitude span
    xs, ys = tr.transform([-180, 180, 0, 0], [0, 0, lat_range[0], lat_range[1]])
    minx, maxx, miny, maxy = xs[0], xs[1], ys[2], ys[3]
    X, Y, W, H = region
    sc = min(W / (maxx - minx), H / (maxy - miny))
    ox = X + (W - (maxx - minx) * sc) / 2
    oy = Y + (H - (maxy - miny) * sc) / 2
    to_slide = lambda px, py: (Inches(ox + (px - minx) * sc), Inches(oy + (maxy - py) * sc))
    proj = lambda lon, lat: to_slide(*tr.transform(lon, lat))

    counts = Counter(NE_NAME.get(r["country"], r["country"]) for r in refineries)
    grp = slide.shapes.add_group_shape()
    grp.name = "World refinery map (editable)"

    def polygon(points, fill, line, name, width=0.3):
        ff = grp.shapes.build_freeform(points[0][0], points[0][1], scale=1.0)
        ff.add_line_segments(points[1:], close=True)
        sh = ff.convert_to_shape()
        sh.name = name
        if fill:
            sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
        else:
            sh.fill.background()
        if line:
            sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(width)
        else:
            sh.line.fill.background()
        sh.shadow.inherit = False
        return sh

    # sea: Robinson outline between the latitude limits
    import numpy as np
    lats = np.linspace(lat_range[0], lat_range[1], 60)
    edge = [proj(180, la) for la in lats] + [proj(-180, la) for la in lats[::-1]]
    polygon(edge, SEA, "B9C7D6", "Map sea", 0.75)
    clip = box(-180, lat_range[0], 180, lat_range[1])
    for _, row in world.iterrows():
        n = counts.get(row["name"], 0)
        fill = LAND0
        for lo, hi, col in SHADES:
            if lo <= n <= hi:
                fill = col
        geom = row.geometry.intersection(clip)
        geoms = geom.geoms if isinstance(geom, MultiPolygon) else [geom]
        for gg in geoms:
            if not isinstance(gg, Polygon) or gg.is_empty:
                continue
            gg = gg.simplify(0.15)
            pts = [proj(lon, lat) for lon, lat in gg.exterior.coords]
            if len(pts) >= 4:
                polygon(pts, fill, BORDER, f"Land {row['name']}", 0.3)
    # markers
    d = Inches(0.085)
    placed = 0
    for s in sites:
        fill, outline, _ = STATUS_STYLE[s["status"]]
        x, y = proj(float(s["lon"]), float(s["lat"]))
        shp = grp.shapes.add_shape(MSO_SHAPE.RECTANGLE if s["status"] == "mine" else MSO_SHAPE.OVAL, x - d // 2, y - d // 2, d, d)
        shp.name = f"Marker {s['id']} {s['name']}"
        shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor.from_string(fill)
        shp.line.color.rgb = RGBColor.from_string(outline or "FFFFFF"); shp.line.width = Pt(0.6)
        shp.shadow.inherit = False
        placed += 1
    return grp, placed
