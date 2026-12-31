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

---

## QUAD-SPIN ’95 — Four records. One hand. Pure analog.

Experimental clean-sheet reconstruction using conventional 1990s turntable, belt-drive and analog mixer principles; no donor hardware has been disassembled or measured. No computer or DSP required during playback.

### Mechanical architecture
Use four 178 mm records centered at (+/-125,+/-125) mm on a 620 mm captive carrier. Record envelope radius = 265.8 mm, leaving 44.2 mm before the carrier edge; adjacent record clearance 72 mm. Tonearm sweep and counterweight clearance are NOT established by this calculation. Use full-scale mockups of four short tonearms mounted to the carrier; enlarge carrier if necessary. Chassis starting envelope 740 x 740 mm. Fit a positive carrier lock, guarded bearing and separate concentric master drive shaft. Carrier rotation is repositioning, not scratching.

### One-hand drive
With carrier locked, central palm grip drives a 40-tooth timing pulley; four equal 40-tooth spindle pulleys are driven by separate belts from a four-level pulley stack. Use 3 mm pitch timing belts, adjustable idlers and bidirectional friction clutches at each spindle. All four shafts rotate in the same direction at nominal 1:1 ratio. Belt planes must be separated and guarded; bearing loads and belt lengths must be determined from actual CAD. FREE disengages all four clutches; LINK engages selected clutches; QUAD engages all four. Use a mechanical interlock preventing carrier unlock while clutches engage. Disconnect motor drive before engaging manual coupling; use break-before-make switching and zero-speed engagement. Do not rigidly couple four powered motors. Use a torque-limiting hub and measure actual hand force. A 0.25 kg uniform 89 mm radius platter has inertia 0.00099 kg m²; four total 0.00396 kg m² before transmission, records and hub. At 20 rad/s² ideal torque is 0.079 N m, excluding friction. This is a sizing estimate, not measured performance.

### Analog electronics
Four donor 33/45 RPM turntable motor assemblies with their original servo boards are the preferred first prototype; retain matched motor, tachometer and controller. Independent fused low-voltage branches, certified external supplies, physical motor power cutoff, no mains on rotor. Four MM cartridges feed separate RIAA preamps on carrier; target 47 kohm input and cartridge-specified capacitance, approximately 40 dB gain at 1 kHz. Use NE5532-class audio op amps with regulated bipolar supply per datasheet. RIAA time constants 3180, 318 and 75 microseconds; verify frequency response against calibrated source. Transfer eight buffered line-level channels plus returns via rated low-noise rotary interface; first prototype may instead use a limited-travel harness with mechanical stops. Keep motor and audio wiring separate, use shielding and single-point grounding as validated by noise measurements. Four stereo channels: gain, three-band EQ, cue, channel fader, A/B/THRU assignment, replaceable low-cut-in crossfader, master and headphone outputs. Use a VCA crossfader circuit or donor analog scratch mixer; never short two active outputs together. No claim of completed circuit schematic.

### Build sequence
1. Build stationary plywood/aluminum mockup with dummy discs and hand-driven belt transmission.
2. Verify equal direction, 1:1 displacement, independent clutch release, carrier lock and guard clearance.
3. Fit four donor motor assemblies and validate electrical isolation from manual mode.
4. Fit tonearms and sacrificial records; verify tracking force, anti-skate, sweep, and scratch stability before using valuable vinyl.
5. Add phono preamps, rotary interface and analog mixer; test each channel independently.
6. Integrate enclosure, emergency motor cutoff, torque limiter and guards. Have a qualified engineer review before powered operation.
7. DJ trial: drums, bass, vocals and samples; one hand on hub and other on crossfader. Begin with slow forward/back scratches, then reversals. Never engage coupling at speed.

### Acceptance targets (unverified)
Four coupled discs follow master within 5 degrees after reversal; no motion transfer in FREE; selected discs only in LINK; carrier cannot unlock in coupled mode; motor cutoff works under fault; no exposed pinch points; independent 33/45 speed within 1%; measure wow/flutter, rumble, hum, crosstalk and tracking skips. Aim for RIAA response within +/-1 dB over 40 Hz–15 kHz and line-level SNR above 65 dB; report measured conditions. No physical prototype or production-ready CAD/PCB is claimed.

### Prototype files
- `variants/95/layout.scad`: parametric packaging model.
- `variants/95/BOM.csv`: preliminary parts list.
- `variants/95/model.py`: ideal kinematic and inertia reference.
- `tests/test_95.py`: reference model tests.
