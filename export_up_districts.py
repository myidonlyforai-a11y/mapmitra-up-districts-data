"""ODbL Share-Alike के लिए: ऐप में लगा बदला हुआ UP-ज़िला डेटा (सरल किया, नाम बदले) खुले GeoJSON में।
वही चयन-तर्क जो tool/build_game.py में है। स्रोत: geoBoundaries gbOpen IND ADM1 (UP-रेखा) और ADM2।
चलाना: python3 tool/export_up_districts.py <data_dir> <out.geojson>
"""
import json, sys, unicodedata
from shapely.geometry import shape, mapping
from shapely.ops import unary_union

D, OUT = sys.argv[1], sys.argv[2]
RENAME = {"Allahabad": "Prayagraj", "Faizabad": "Ayodhya", "Kanshiram Nagar": "Kasganj", "Mahamaya Nagar": "Hathras",
          "Jyotiba Phule Nagar": "Amroha", "Samli": "Shamli", "Kheri": "Lakhimpur Kheri",
          "Sant Ravidas Nagar (Bhadohi)": "Bhadohi", "Bara Banki": "Barabanki", "Mahrajganj": "Maharajganj"}
plain = lambda n: "".join(c for c in unicodedata.normalize("NFKD", n) if not unicodedata.combining(c))
a1 = json.load(open(f"{D}/geoBoundaries-IND-ADM1_simplified.geojson"))
up = unary_union([shape(f["geometry"]).buffer(0) for f in a1["features"] if plain(f["properties"]["shapeName"]) == "Uttar Pradesh"])
feats = []
for f in json.load(open(f"{D}/geoBoundaries-IND-ADM2_simplified.geojson"))["features"]:
    g = shape(f["geometry"]).buffer(0)
    if g.is_empty or g.intersection(up).area / g.area < 0.3:
        continue
    raw = f["properties"]["shapeName"]
    g = g.simplify(0.01, preserve_topology=True)
    feats.append({"type": "Feature", "properties": {"name": RENAME.get(raw, raw), "geoBoundaries_name": raw},
                  "geometry": json.loads(json.dumps(mapping(g), default=list))})
assert len(feats) == 75
feats.sort(key=lambda f: f["properties"]["name"])
json.dump({"type": "FeatureCollection", "features": feats}, open(OUT, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(len(feats), "districts ->", OUT)
