# QUAD-SPIN

**One Hand. Four Decks. Total Control.**

Newport River Company — Open Research. Innovation. Imagination.

An open hardware five-axis DJ controller: four independent circular jog wheels on one continuously rotating circular carrier. The master axis can reposition decks or control grouped audio. Status: experimental design and executable reference model, not a validated physical MVP.

## Build
Read docs/ENGINEERING.md, docs/DJ.md and hardware/BOM.csv. Run the reference tests with `python -m unittest discover -s tests`. Render the layout using OpenSCAD with hardware/layout.scad. The CAD is a packaging study, not fabrication-ready. Firmware and Mixxx integration require hardware qualification.

## Licensing
Proposed hardware CERN-OHL-S-2.0, software GPL-3.0-or-later, documentation CC BY-SA 4.0; see LICENSES.md. No third-party branding or endorsement.
