# 04 — PCB aesthetics

> **Everything on this page is PROPOSED.** The SOP defines no PCB rules. These are common-practice drafts for the maintainers to accept, edit or delete one by one. Do not treat as policy until the PROPOSED tag is removed.

1. PROPOSED Silkscreen text: all reference designators readable, ≥ 0.8 mm height / 0.15 mm stroke, no text over pads or vias, oriented in at most two directions (0° and 90°).
2. PROPOSED Reference designators visible on silkscreen (or fab layer where space is lacking); values hidden by default.
3. PROPOSED Polarity, pin-1 and connector orientation marked on silkscreen.
4. PROPOSED Board name, version (`vX`/`vN`) and date on silkscreen; Mecatron logo footprint (`Mecatron_Logo` in the library) on every board.
5. PROPOSED Board outline on `Edge.Cuts` is a single closed shape; corners rounded (≥ 1 mm radius) unless the mechanical design needs otherwise.
6. PROPOSED Mounting holes M3 on a grid; keep-out around them for standoffs.
7. PROPOSED Copper: 45°/90° tracks, no acute angles, ground pours stitched; teardrops on thin tracks where supported.
8. PROPOSED Placement: aligned to a grid, like parts in matching orientation, connectors on board edges.
9. PROPOSED DRC clean against the fab house rules (JLCPCB capabilities) before review; screenshot of the DRC report included in the review package.

Open question for the maintainers: which of these become policy, and does the logo rule apply to all boards?
