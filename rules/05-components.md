# 05 Component selection

1. THT parts are always hand-soldered. They do not need to be on JLCPCB. Each THT part must have sourcing details: supplier (Taobao, Element14, Cytron, Shopee, and so on) and a link. **ENFORCED** in the Mecatron-Kicad parts database (`scripts/validate_parts_db.py`). **REVIEW** in project BOMs.
2. SMD parts are always assembled by the fab house (PCBA). Each SMD part must have an LCSC part number.
3. Use JLCPCB Basic parts when possible. An Extended part needs a one-line reason in the BOM or the PR.
4. The smallest SMD package is 0603. Do not use 0402, 0201 or 01005. **ENFORCED** on BOM CSV files by `tools/check_repo.py`.
5. Prefer parts from the library parts database.
