# 05 — Component selection

1. **THT parts are always hand-soldered.** They are exempt from JLCPCB availability rules but **must have sourcing details**: supplier (Taobao, Element14, Cytron, Shopee, …) and a link. **ENFORCED** in the Mecatron-Kicad parts database (`scripts/validate_parts_db.py`); **REVIEW** in project BOMs.
2. **SMD parts are always PCBA** (assembled by the fab house) and must have an LCSC part number.
3. **Always prioritise JLCPCB Basic parts** whenever possible. An Extended part needs a one-line justification in the BOM or PR.
4. **Smallest SMD package is 0603.** 0402, 0201 and 01005 are not allowed. **ENFORCED** on BOM CSV files by `tools/check_repo.py`.
5. Prefer parts already in the library's parts database.
