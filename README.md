# SOG

A companion to help you read your Bible more, built by Theo Buenaflor.

Open it at **https://sogextension.github.io/**

The Bible text is reproduced exactly from published sources and checked word for word; see the Fidelity Report inside the app (Library → Fidelity report).

## Sources and credits
- **King James Version (1769)**, **American Standard Version (1901)**, **Young's Literal Translation (1898)**, **World English Bible**: public domain (eBible.org, CrossWire, Project Gutenberg).
- **Berean Standard Bible**: public domain, dedicated by its publisher (bereanbible.com).
- **Strong's lexicon data**: Open Scriptures, CC BY-SA. **Strong's dictionaries, Easton's, Smith's, Hitchcock's, Nave's Topical Bible, Treasury of Scripture Knowledge**: public domain (CrossWire).
- **People, places and events**: Theographic Bible Metadata, CC BY-SA 4.0 (with OpenBible.info locations).
- **Map outline**: Natural Earth, public domain.
- **Live satellite map**: Sentinel-2 cloudless by EOX IT Services GmbH (https://s2maps.eu), contains modified Copernicus Sentinel data 2016, CC BY 4.0. Map library: Leaflet (BSD-2-Clause).
- **Satellite map**: “Near east satellite image”, Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Near_east_satellite_image.jpg), CC BY-SA 4.0; cropped and aligned to latitude and longitude.
- **Paintings**: Old Master works in the public domain, via Wikimedia Commons; each painting's source is listed in the Fidelity Report.

Study data derived from CC BY-SA sources remains available under CC BY-SA 4.0.

## Short answers in Search

Common Bible questions ("Where was Jesus born?") get a 1–5 word answer above the
verses. The answers come from a checked list in `data/answers/`, never from
guessing: `check_answers.py` confirms that every cited verse exists and contains
the answer, and `test_match.js` confirms that the matcher answers only when a
question clearly fits. Everything works offline. When `answers.json` changes,
bump `DATA` in `sw.js` so phones fetch the new list.
