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
  - Open-source aspects: Printable capillary holders, alignment jigs, documented sourcing.  
  - Interfaces: Mechanical mounts, fluidic connections to reservoirs, optical / detection window.

- Electrodes & buffer reservoirs  
  - Purpose: Create the electric field and hold inlet/outlet buffers.  
  - Function: Inert electrodes (e.g., platinum wire) immersed in reservoirs that contact capillary ends.  
  - Open-source aspects: DIY electrode guides, 3D models for reservoirs.  
  - Interfaces: Electrical connection to HV supply, mounting fixtures, fluidic contact.

- High-voltage (HV) supply & safety  
  - Purpose: Provide a stable adjustable DC voltage (often up to kV) to form the pH gradient.  
  - Function: Regulated HV source with current limiting and emergency shutdown.  
  - Open-source aspects: Reference designs for HV modules (note: high voltage is hazardous — follow strict safety standards).  
  - Interfaces: HV outputs to electrodes, control input (analog or digital) for firmware.

- Sample injection / fluidics  
  - Purpose: Introduce samples reproducibly into the capillary.  
  - Function: Manual micro‑syringe injection, electrokinetic injection, or controlled micro‑pumps.  
  - Open-source aspects: 3D printed syringe holders, open pump modules.  
  - Interfaces: Mechanical interfaces to capillary, control signals for automated pumps.

- Temperature control  
  - Purpose: Stabilize separations (improve repeatability and resolution).  
  - Function: Peltier modules or chamber heating/cooling with PID control and temperature sensors.  
  - Open-source aspects: PID firmware examples, printable mounts for thermoelectric elements.  
  - Interfaces: Sensor & driver signals to controller/firmware, mechanical attachment to capillary holder.

- Detection system (optical / electrochemical)  
  - Purpose: Measure focused analytes to produce chromatogram-like signals.  
  - Function: UV/Vis LED + photodiode, fluorescence (laser + PMT/APD), or electrochemical sensors.  
  - Open-source aspects: LED/photodiode detector designs, camera-based detectors, documented optics mounts.  
  - Interfaces: Mechanical alignment to capillary window, analog front-end to amplifier/ADC.

- Analog front-end & data acquisition  
  - Purpose: Amplify, filter and digitize detector signals.  
  - Function: Transimpedance amplifiers, filters, and ADCs (16–24 bit where required).  
  - Open-source aspects: Reference PCB designs for TIA and ADC front-ends.  
  - Interfaces: Detector → amplifier → MCU/PC; synchronization with HV and injection status.

- Control firmware & user software  
  - Purpose: Coordinate HV, pumps, temperature control, injection timing and data logging/analysis.  
  - Function: Embedded firmware (MCU) for real‑time control and a desktop/web GUI or CLI for experiment setup and data processing.  
  - Open-source aspects: Python GUI (Qt), web interfaces, example firmware (PlatformIO/Arduino/STM32).  
  - Interfaces: Serial/USB/Ethernet between host and controller; APIs for acquisition and analysis.

- Enclosure, mounts & safety features  
  - Purpose: Mechanical support, user protection, electrical isolation and emergency stop.  
  - Function: 3D‑printed or machined chassis, interlocks, HV shielding and grounding.  
  - Open-source aspects: CAD (STEP/FreeCAD) files, assembly guides, safety checklists.  
  - Interfaces: Physical mounting points; safety inputs to controller.

- Documentation, BOM & licensing  
  - Purpose: Enable reproducibility, safe reproduction and community collaboration.  
  - Function: Full BOM, schematics, PCB layouts, CAD, assembly and safety manuals, test procedures.  
  - Open-source aspects: Clear licenses (CERN‑OHL/TAPR for hardware, MIT/BSD for software, CC for docs).  
  - Interfaces: Version control, issue trackers, test artifacts.

## System interactions (summary)
1. User configures run parameters in GUI → parameters sent to controller.  
2. Controller arms system, regulates temperature, and triggers injection.  
3. HV is applied to electrodes while controller monitors current and safety interlocks.  
4. Detector continuously measures signal; analog front-end conditions signal and ADC forwards data to host.  
5. Host software visualizes, stores and analyzes data; safety FSM will remove HV on fault.

## Open-source and safety notes
- Open documentation, modular designs and permissive licensing accelerate reuse.  
- High voltage, glass capillaries and chemicals are hazardous — include explicit safety documentation, interlocks, isolation, and local legal compliance.  
- Recommend modular HV subsystem with clear warnings and hardware-level cutoffs.

## Short summary
A cIEF instrument integrates fluidics (capillary, reservoirs, injection), HV generation and safety, temperature control, detection and data acquisition, plus control firmware and user software. For open-source projects, provide full mechanical/electrical documentation, tested reference designs, and comprehensive safety guidance.


-------------

// ...existing code...

## Hardware hierarchy (tree, hardware-focused)

- Hardware
    - Mechanical & Fluidic
        - Capillary assembly
            - Capillary tube (glass/polymer)
            - Capillary holder / alignment jig
            - Detection window / optical access
            - Mounting brackets & seals
        - Reservoirs & electrodes
            - Anode / cathode reservoirs
            - Electrodes (e.g., Pt wire) and electrode holders
            - Fluidic connectors, tubing, valves
        - Sample injection
            - Manual syringe holder
            - Electrokinetic injector / micro‑pump module
            - Injection alignment and fixtures
    - Electrical & Power
        - High‑voltage (HV) subsystem
            - HV supply module (regulated, current‑limited)
            - HV control interface (DAC / digital control)
            - HV safety hardware (cutoffs, relays, opto‑isolation)
        - Low‑voltage power distribution (3.3V, 5V, 12V)
        - Grounding, shielding, EMC layout
    - Temperature control
        - Peltier modules or heater elements
        - Heat spreader / heat sink, thermal insulation
        - Temperature sensors (NTC/RTD/thermistor)
        - PID driver / control electronics
    - Detection & Analog front‑end
        - Optical detection
            - Light source (LED/laser), optics and mounts
            - Photodiode / PMT / camera sensor
        - Optional electrochemical detector
        - Transimpedance amplifier (TIA), filters, ADC
        - Signal conditioning, synchronization & trigger lines
    - Control electronics (embedded & interfaces)
        - MCU / SoC (real‑time control)
        - Motor / pump drivers, valve drivers
        - Isolated comms: USB/Serial, Ethernet, Wi‑Fi
        - Safety controller / watchdog and interlocks
    - Enclosure, mounts & safety
        - Chassis / frame, component mounting panels
        - HV shielding, interlock switches, emergency stop
        - Insulation, labels, access panels and connectors
    - Test & service interfaces
        - Test points, measurement connectors, calibration ports
        - Serviceable mounts for capillaries and detectors
    - Documentation & hardware artefacts
        - Schematics, PCB layouts, BOMs
        - CAD files (STEP/FreeCAD), assembly guides, safety docs

// ...existing code...
```// filepath: c:\Users\efame275\HTWD-OSH-cIEF\res\concept\system-overview.md
// ...existing code...

## Hardware hierarchy (tree, hardware-focused)

- Hardware
    - Mechanical & Fluidic
        - Capillary assembly
            - Capillary tube (glass/polymer)
            - Capillary holder / alignment jig
            - Detection window / optical access
            - Mounting brackets & seals
        - Reservoirs & electrodes
            - Anode / cathode reservoirs
            - Electrodes (e.g., Pt wire) and electrode holders
            - Fluidic connectors, tubing, valves
        - Sample injection
            - Manual syringe holder
            - Electrokinetic injector / micro‑pump module
            - Injection alignment and fixtures
    - Electrical & Power
        - High‑voltage (HV) subsystem
            - HV supply module (regulated, current‑limited)
            - HV control interface (DAC / digital control)
            - HV safety hardware (cutoffs, relays, opto‑isolation)
        - Low‑voltage power distribution (3.3V, 5V, 12V)
        - Grounding, shielding, EMC layout
    - Temperature control
        - Peltier modules or heater elements
        - Heat spreader / heat sink, thermal insulation
        - Temperature sensors (NTC/RTD/thermistor)
        - PID driver / control electronics
    - Detection & Analog front‑end
        - Optical detection
            - Light source (LED/laser), optics and mounts
            - Photodiode / PMT / camera sensor
        - Optional electrochemical detector
        - Transimpedance amplifier (TIA), filters, ADC
        - Signal conditioning, synchronization & trigger lines
    - Control electronics (embedded & interfaces)
        - MCU / SoC (real‑time control)
        - Motor / pump drivers, valve drivers
        - Isolated comms: USB/Serial, Ethernet, Wi‑Fi
        - Safety controller / watchdog and interlocks
    - Enclosure, mounts & safety
        - Chassis / frame, component mounting panels
        - HV shielding, interlock switches, emergency stop
        - Insulation, labels, access panels and connectors
    - Test & service interfaces
        - Test points, measurement connectors, calibration ports
        - Serviceable mounts for capillaries and detectors
    - Documentation & hardware artefacts
        - Schematics, PCB layouts, BOMs
        - CAD files (STEP/FreeCAD), assembly guides, safety docs

// ...existing code...


------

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

If you want, I can:
- generate a CSV BOM (Digi‑Key/Mouser columns) for this list, or
- propose exact vendor+part numbers for each item and assemble a purchasable BOM.


---------

# cIEF — System Architecture (visual)

Below is a compact visualisation of the system architecture showing major hardware and software blocks and their primary interactions.

User / Host
  ┌──────────────┐
  │  GUI / CLI   │  ← user config, visualize, store results
  └──────┬───────┘
         │ USB / Ethernet / Wi‑Fi / Serial
         ▼
  ┌────────────────────┐
  │ Host PC / Data Hub │  ← data processing, analysis, archive
  └──────┬────┬────────┘
         │    │
   control│    │ raw data / commands
         ▼    ▼
  ┌────────────────────────────────────────────┐
  │ Embedded Controller / MCU (real‑time core) │
  │ - run sequences, PID loops, safety FSM     │
  │ - ADC interfacing, timing, GPIO            │
  └──────┬────┬────┬──────────┬──────────┬─────┘
         │    │    │          │          │
         │    │    │          │          │
         │    │    │          │          │
         │    │    │          │          │
       LV│  Pump  Temp      Analog      HV enable / control
   power │ drivers drivers   front‑end    (DAC / TTL / relay)
         │    │    │          │          │
         ▼    ▼    ▼          ▼          ▼
  ┌────────┐ ┌────────┐ ┌────────────┐ ┌────────────┐
  │ Pumps  │ │ Peltier│ │ Detector + │ │ HV module  │
  │ /Valve │ │ driver │ │ optics     │ │ (0–kV, ILIM)│
  └──┬─────┘ └──┬─────┘ └────┬───────┘ └────┬───────┘
     │          │           │                │
     │          │           │                │
     │          │           │                │
     │          │           │                │
     ▼          ▼           ▼                ▼
  ┌───────────────────────────────────────────────────────┐
  │                      Capillary Assembly               │
  │ - capillary tube, ferrules, mounts, detection window  │
  │ - fluidic contact to reservoirs (anode / cathode)     │
  └───────────────────────────────────────────────────────┘
                              ▲
                              │
                   electrodes / buffer reservoirs
                              │
                              ▼
                         Safety & Enclosure
  ┌───────────────────────────────────────────────────────┐
  │ - Interlocks, HV shielding, emergency stop, grounding │
  │ - Service ports, test points                          │
  └───────────────────────────────────────────────────────┘

Data & signal flow summary:
- Control commands: Host → MCU → pumps / temp / HV / injection.
- Measurement path: Detector → analog front‑end (TIA/filters) → ADC → MCU → Host.
- Safety path: Sensors / current monitors → MCU safety FSM → immediate HW cutoffs (relay / HV disable).
- Power: LV rails power MCU, drivers, detectors; isolated HV powers electrodes.

Legend (examples):
- HV module: commercial 0–5 kV module with remote enable and current limit.
- Detector & AFE: LED/laser → photodiode → TIA → ADC (16–24 bit).
- Temp control: Peltier + thermistor/RTD → PID driver.
- Pumps: micro‑syringe or peristaltic micro‑pump with driver.

Notes:
- Keep HV and analog front‑end physically separated (shielding, ground strategy).
- Hardware safety layers: hardware interlock that cuts HV independent of MCU, plus MCU watchdog to enforce shutdown.
- Use isolated communications (USB isolator, opto‑isolators) where HV proximity exists.


-------

// ...existing code...

## Fluidic flow visualization (hardware-focused)

Simple ASCII diagram showing fluid reservoirs, injection path through the capillary, detection and waste:

Reservoir side view (flow direction left → right)
[Anode Reservoir] (HV+) ──┬── Electrode (Pt) ──┬──► Capillary Inlet ───────────────┬────────► Capillary Outlet ──┬── Electrode (Pt) ──┬── [Cathode Reservoir] (HV-)
                          │                     │                              │                        │                     │
                          │                     │                              │                        │                     │
                    (buffer headspace)     [Injection valve/pump]           [Detection window]        [Waste valve]        (buffer)
                                               ▲                              │                        │
                                               │                              │                        │
                                          [Sample reservoir]                   │                        │
                                               │                              │                        │
                                            (syringe)                          ▼                        ▼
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

Safety note:
This diagram is a hardware flow overview only. No chemical protocols or reagent formulations are given. High voltage, pressurised fluids and laboratory chemicals require trained personnel, appropriate PPE, and local safety/compliance measures.
  
// ...existing code...

