# QUAD-SPIN

**One Hand. Four Decks. Total Control.**

Newport River Company — Open Research. Innovation. Imagination.

An open hardware five-axis DJ controller: four independent circular jog wheels on one continuously rotating circular carrier. The master axis can reposition decks or control grouped audio. Status: experimental design and executable reference model, not a validated physical MVP.

## Build
Read docs/ENGINEERING.md, docs/DJ.md and hardware/BOM.csv. Run the reference tests with `python -m unittest discover -s tests`. Render the layout using OpenSCAD with hardware/layout.scad. The CAD is a packaging study, not fabrication-ready. Firmware and Mixxx integration require hardware qualification.

## Licensing
Proposed hardware CERN-OHL-S-2.0, software GPL-3.0-or-later, documentation CC BY-SA 4.0; see LICENSES.md. No third-party branding or endorsement.

## One-hand four-disc concept
The defining feature is a central palm-grip hub attached to the rotating carrier. One hand rotates the entire assembly and simultaneously controls all four audio decks in MASTER ALL mode. Individual wheels remain independently manipulable. In REPOSITION mode the carrier moves without audio changes. GROUP mode selects a subset. The other hand remains free for mixing.

### Physical versus digital spin
Carrier rotation alone orbits all four discs; it does not spin them about their own axes relative to the carrier. The manual MVP uses master encoder motion to command all four audio decks together. A future physical synchronized-spin variant must additionally rotate each wheel about its own axis using four controlled motors or a disengageable mechanical transmission. A fixed gear train alone would compromise independent control. Prefer independent motor servos with electronic coupling, torque limits, and safe disengagement. Gear ratios shown in concept artwork are illustrative, not specifications.

### Acceptance
With all four decks selected, one hand on the hub must command equal signed normalized jog displacement on all four decks, including reversal and braking. Touch engagement and release must be synchronized. Independent mode must isolate each deck. Reposition must not affect audio. Test simultaneous local and master input, mode changes, disconnects, and latency. Physical synchronized self-rotation is a separate unvalidated milestone.

## Engineering specifications
### Geometry
Carrier diameter 460 mm; four 150 mm jog wheels at x,y = +/-82 mm. Outer wheel envelope 191 mm radius, leaving 39 mm radial margin. Adjacent wheels have 14 mm clearance. Fixed chassis approximately 560 x 560 mm. Use a supported central bearing and captive carrier; verify load ratings, deflection, tolerances and finger access before fabrication. Fit a stationary perimeter guard and enclosed underside. No exposed gears.
### Electronics
Manual free-spinning MVP: five incremental quadrature encoders, four touch sensors, five RP2040-class encoder interfaces or a single controller with sufficient hardware counters. Rotor MCU reads four local encoders; fixed MCU reads master encoder. Use a rated low-voltage slip ring for 5 V, ground and differential RS-485; never route mains through it. Use fused certified external 5 V supply sized from measured current; local decoupling and ESD protection. Verify slip-ring signal integrity and ground continuity. USB MIDI from fixed MCU to host. Separate stationary mixer controls (four faders, EQ, cue, play, crossfader).
### Protocol
Rotor sends sequence, timestamp, four signed accumulated encoder counts, touch bitmask and CRC. Fixed controller rejects corrupt or stale frames, resets baseline on reconnect, never emits accumulated motion after reconnect. Target 1 kHz acquisition and 100 Hz reporting; measure actual latency. MIDI CC 16–19 local jog, 20 master, relative two's complement (1..63 positive, 65..127 negative); split large deltas. Touch CC 32–35, mode CC 40. Master reposition mode emits no audio movement; group mode routes master delta only to selected decks. Local encoders measure relative to carrier; never add master motion implicitly.
### Assembly
1. Print scale layout; verify reach and clearance. 2. Build fixed chassis and captive bearing carrier. 3. Fit four manual wheels and encoders, check runout. 4. Install guarded slip ring and low voltage wiring. 5. Bench-test encoder direction, packet integrity and disconnect behavior. 6. Connect USB MIDI to Mixxx and map controls. 7. Test with headphones before speakers.
### Motorized follow-on
Five motor axes require independent torque/current limits, overspeed protection, physical power disconnect, guarded pinch zones, dynamic balance, thermal testing and qualified mechanical review. Do not energize motors until risk assessment and fault testing pass. Manual MVP has no motor drive.
### Acceptance
All five axes independently detected; 100 full carrier turns without cable twist or communication fault; no unexpected deck movement during reposition; simultaneous local and group motion deterministic; disconnect causes no stuck touch or stale motion; measure end-to-end latency (target under 20 ms); inspect guards and stability. These are targets, not measured results.

## DJ operating instructions
Use Mixxx four decks. Load music on 1/2 and loops or vocals on 3/4. Map each local jog to its deck's scratch/jog behavior and touch to scratch engagement. Master default is REPOSITION: rotate carrier to bring any wheel closer without changing playback. GROUP mode applies relative master motion to selected decks; require deliberate mode activation and visible indication. Group scratch must engage and release selected deck scratch states together. Start with synchronized tracks; practice slow master moves, then individual scratches, then combined moves. Keep master gain low and use headphones. Mapping must be verified against the installed Mixxx version; no production mapping is claimed.

## Prototype bill of materials

```csv
item,quantity,notes
Carrier,1,460 mm prototype plate
Jog wheel,4,150 mm manual
Central bearing,1,captive load-rated
Jog bearings,4,low friction
Quadrature encoder,5,incremental
Touch sensor,4,capacitive
MCU board,2,RP2040 class
RS485 transceiver,2,3.3 V compatible
Slip ring,1,rated for power and differential data
External supply,1,certified 5 V sized by measurement
Guard and enclosure,1,custom
Faders,5,four channels and crossfader
```
