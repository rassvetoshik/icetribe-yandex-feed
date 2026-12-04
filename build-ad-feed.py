"""Generate the advertising feed from the current ICETRIBE catalog."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

source, mapping, destination = map(Path, sys.argv[1:])
tree = ET.parse(source)
offers = tree.findall("./shop/offers/offer")
copy = json.loads(mapping.read_text())["offers"]
if not offers:
    raise ValueError("Empty catalog")
seen = set()
for offer in offers:
    sku = offer.get("id")
    if not sku or sku in seen or not offer.findtext("price") or offer.get("available") not in {"true", "false"}:
        raise ValueError(f"Invalid source offer: {sku}")
    seen.add(sku)
    if sku in copy:
        for field in ("name", "description"):
            offer.find(field).text = copy[sku]["after"][field]
temp = destination.with_suffix(".tmp")
tree.write(temp, encoding="utf-8", xml_declaration=True)
temp.replace(destination)
