// Created using Copilot

# cIEF — Component Overview (Concept)

Short description  
This document lists the essential components of a capillary isoelectric focusing (cIEF) instrument, their purpose, basic function, and how they interact. Emphasis is on solutions suitable for open‑source hardware projects.

## Purpose
A cIEF instrument separates and focuses proteins or charged molecules along a pH gradient inside a capillary so each species concentrates at its isoelectric point (pI). Outputs are detected and analyzed as sharp peaks (optical or electrical).

## Main components (brief)

- Capillary (separation medium)  
  - Purpose: Physical locus of separation containing buffer, ampholytes and sample.  
  - Function: Thin glass or polymer capillary (typical ID 20–100 µm).  

- Electrodes & buffer reservoirs  
  - Purpose: Create the electric field and hold inlet/outlet buffers.  
  - Function: Inert electrodes (e.g., platinum wire) immersed in reservoirs that contact capillary ends.  

- High-voltage (HV) supply & safety  
  - Purpose: Provide a stable adjustable DC voltage (often up to kV) to form the pH gradient.  
  - Function: Regulated HV source with current limiting and emergency shutdown.  

- Sample injection / fluidics  
  - Purpose: Introduce samples reproducibly into the capillary.  
  - Function: Manual micro‑syringe injection, electrokinetic injection, or controlled micro‑pumps.  

- Temperature control  
  - Purpose: Stabilize separations (improve repeatability and resolution).  
  - Function: Peltier modules or chamber heating/cooling with PID control and temperature sensors.  

- Detection system (optical / electrochemical)  
  - Purpose: Measure focused analytes to produce chromatogram-like signals.  
  - Function: UV/Vis LED + photodiode, fluorescence (laser + PMT/APD), or electrochemical sensors.  

- Analog front-end & data acquisition  
  - Purpose: Amplify, filter and digitize detector signals.  
  - Function: Transimpedance amplifiers, filters, and ADCs (16–24 bit where required).  

- Control firmware & user software  
  - Purpose: Coordinate HV, pumps, temperature control, injection timing and data logging/analysis.  
  - Function: Embedded firmware (MCU) for real‑time control and a desktop/web GUI or CLI for experiment setup and data processing.  





# cIEF — Specific Hardware BOM (reference setup)

Important: High voltage, optics and chemicals are hazardous. Verify compatibility, ratings and local safety rules before purchase or assembly.

## Summary
Reference open‑source‑friendly hardware setup for a benchtop cIEF system (single capillary, optical detection). Quantities assume one instrument.

---

## Fluidics & Capillary
- Fused silica capillary, 50 µm ID × 360 µm OD, length 60 cm — Polymicro / Molex or Fisher Scientific — qty 3 (spares)  
  - Notes: one working, one calibration, one spare.
- Capillary ferrules and fittings (PTFE/PEEK) for 360 µm OD — e.g., Upchurch/Idex PEEK fittings — qty set
- Micro syringes (10 µL and 100 µL) — Hamilton 701N (10 µL), 801N (100 µL) — qty 2 each
- Reservoirs (3D printed or polycarbonate vials) + silicone septa — qty 2

## Electrodes & Consumables
- Platinum wire 0.5 mm diameter, 99.9% Pt — Alfa Aesar / Goodfellow — 1 m  
- Platinum foil or mesh (optional) for electrodes — qty 2 pieces
- Buffer chemicals, ampholytes, cleaning solvents — per protocol (not listed as parts)

## High‑Voltage Subsystem
- HV DC‑DC module, adjustable 0–5 kV, current limit (board/module) — e.g., EMCO/Q‑series or hobby HV module (verify ratings) — qty 1  
  - Example reference: EMCO Q series (choose output and power rating per protocol) or commercial 0–5 kV module from reputable supplier.
- HV enable/control interface (optocoupler / HV relay with isolation) — e.g., opto‑isolated SSR + HV relay board — qty 1
- HV safety interlock/key switch, emergency stop, HV bleeder resistor (rated for kV) — qty each 1

## Low‑Voltage Power & Distribution
- DC power supply, 12 V, 5 A (for fans/pumps/Peltier drivers) — Mean Well LRS‑100‑12 or similar — qty 1
- 5 V, 3 A regulator / buck converter for MCU / logic — e.g., Pololu 5V regulator — qty 1
- Power distribution board / terminal block including fuses — qty 1

## Control Electronics & MCU
- Development board (real‑time MCU) — STM32F407 Nucleo or STM32F4xx dev board (or Raspberry Pi 4 + microcontroller for real‑time tasks) — qty 1
- Isolation: USB isolator (for safe host connection) — qty 1
- RTC module (optional), status LEDs, push buttons, encoder for UI — qty as needed

## Temperature Control
- Peltier module 40×40 mm, 12 V nominal (for capillary mount) — qty 1  
- Peltier driver (H‑bridge or dedicated TEC controller, current rated ≥6 A) — qty 1  
- Temperature sensor: PT1000 or NTC 10k (4‑wire recommended for accuracy) — qty 1

## Detection & Analog Front‑End
- Light source: UV LED or laser diode, example 365 nm LED with collimating lens (or 280–295 nm LED for protein absorbance) — qty 1  
- Photodiode detector: BPW34 (silicon) or Hamamatsu S1223 (higher sensitivity) — qty 1  
- Transimpedance amplifier op amp: OPA627 or OPA140 / OPA827 (low noise) — qty 2 (TIA + buffer)  
- Analog filter components (passives) and anti‑aliasing — per schematic
- ADC: 24‑bit ADC or delta‑sigma front end e.g., TI ADS1256 or ADS1262 module — qty 1

## Mechanical & Enclosure
- 3D printed capillary holder and mounts (files in repo) — qty 1 set  
- Aluminium base plate 200×150×5 mm — qty 1  
- Fasteners, standoffs, rubber feet, mounting brackets — assorted

## Cables, Connectors & Misc
- SMB/BNC connectors for analog signals — qty 2  
- High‑voltage cables and insulated connectors (rated > specified kV) — qty as required  
- USB cable (isolated if possible) — qty 1  
- Wire, heatshrink, terminal blocks, cable ties — assorted

## PCB & Electronics Fabrication
- Main control PCB (custom) — 1 assembled or breadboard prototype  
- Analog front‑end PCB (separate shielding for TIA/HV routing) — 1  
- HV module mounting board with isolation slots — 1

## Tools & Calibration
- Multimeter (2 kV probe if measuring HV) — qty 1  
- Oscilloscope (≥50 MHz) for signal debugging — qty 1  
- UV/Vis reference standard (for detector calibration) — qty 1

## Documentation/Software
- Schematics, PCB gerbers, CAD files, BOM in CSV — included in repo  
- Firmware: PlatformIO or STM32Cube project — included in repo  
- Host software: Python/Qt GUI and CLI — included in repo

---

## Notes & sourcing
- Where possible choose components available from Digi‑Key, Mouser, Farnell, or major lab suppliers.  
- HV modules vary widely; pick a module with integrated current limit and remote enable. For open‑hardware, document testing and include hardware interlocks.  
- Costs estimate (very rough): €2k–€6k depending on HV module, detector choice and custom PCBs.

---




-------


## Fluidic flow visualization (hardware-focused)

Simple ASCII diagram showing fluid reservoirs, injection path through the capillary, detection and waste:

Reservoir side view (flow direction left → right)
[Anode Reservoir] (HV+) ──┬── Electrode (Pt) ──┬──► Capillary Inlet ──────────┬───► Capillary Outlet ──┬── Electrode (Pt) ──┬── [Cathode Reservoir] (HV-)
                          │                    │                              │                        │                    │
                          │                    │                              │                        │                    │
                    (buffer headspace)     [Injection valve/pump]           [Detection window]        [Waste valve]       (buffer)
                                               ▲                              │                        │
                                               │                              │                        │
                                          [Sample reservoir]                  │                        │
                                               │                              │                        │
                                            (syringe)                         ▼                        ▼
                                                                        [Optical detector]        [Waste collection]

Annotations / components:
- Anode/Cathode reservoirs: hold buffer that contacts capillary ends; electrodes immersed here.
- Electrode (HV): supplies the high-voltage gradient across capillary.
- Injection valve / pump: directs sample into capillary (manual syringe, electrokinetic injection or pump + valve).
- Capillary: enclosed separation channel with detection window region.
- Detection window: optical access (LED/laser → photodiode/ADC) aligned to capillary.
- Waste valve / collection: directs effluent to waste or to a collection vial.
- Temperature control (not shown in line): Peltier block or thermal stage sits around capillary near the detection zone.
- Safety elements: HV interlock, leakage detection, and overflow sensors on reservoirs.

Typical flow/control interactions (sequence):
1. System primes buffers: valves route buffer into reservoirs and wet capillary (pumps/pressure).  
2. Sample injection: injection valve or electrokinetic pulse introduces sample plug into capillary.  
3. Focusing/run: HV applied across electrodes; fluids largely stationary inside capillary (electrokinetic migration forms pH gradient).  
4. Detection: detector monitors capillary window; analog front‑end digitizes signal.  
5. Post‑run: valves route capillary flush to waste or cleaning buffers; pumps purge and prepare for next run.

Control & monitoring points:
- Valve states and pump control (MCU outputs / drivers).  
- Reservoir level and overflow sensors.  
- Capillary temperature sensor (PID control).  
- HV current monitor and interlock (hardware shutdown independent of MCU).  
- Detector/AFE health and ADC readings.


