# **Dormant Thread: Lane B Living Specification (Merged v8.11, Single Source of Truth)**

**Merge Note (MERGE-SPRINT-01 Item \#2, Snapshot 149-35, 2026-12-26, :05/:35 World/Lore Continuity & Addendum Merger Specialist):** This living Google Doc consolidates raw base file LANE-B-RUNE-MAGIC-SPEC.md (v7, 80,230 B, archived to 04\_Archive\_Backups ID retired-drive-doc) and addendum LANE-B-V8-ADDENDUM-DT-RIP-CMP-01-COM-01-TIM-01.md (v8.11, 57,371 B Doc / 93,837 exported chars, archived to 04\_Archive\_Backups ID retired-drive-doc) with zero lost content. All markdown pipe tables were converted to native HTML tables and horizontal triple-dash rules removed. Stale pending :25/:55 Independent Verifier (ed3eeba3) handoff notes were updated to active :25/:55 Independent Clean-Context Verifier (ed3eeba3). Status of newly merged doc remains implemented-unverified (unblocks DT-SEAM-S4-01 e4\_thermal\_penalty\_delta for :05/:35 Systems).

## **Part I: Base Specification (v7, Sections 0 to 13.3)**

# **Dormant Thread: Wave 1 Lane B Specification**

Version: v6 (Patched 2026-12-25 :20 Cluster B Fixer Tick; DT-DISC-P02, DT-PROG-04, DT-DISC-H05 added in Section 12; stale Plan ID synced; implemented-unverified)

# **Fantasy Rune-Circle Magic and Reverse-Engineered Turing-Complete System**

Status: Wave 1 Draft Candidate (v0.2 to v0.3 Spine Input)  
Lane: B (Electric-vs-Mana Coupling, Relays, and Bounded Rune Grammar)  
Target Version: Pre-Code Spec v0.3  
Anchors Read:  
\- Dormant Thread \- Game Spec v0.2 (Drive ID: retired-drive-doc)  
\- DORMANT-THREAD-SPEC-REFINEMENT-PLAN (Google Doc ID: 1S11W\_Lu6\_wKZQzNyriqKJeyOaQeFuFmeo-oZCiHLyJY)  
Hard Constraints Honored:  
\- Zero runtime LLM in any game loop (100 percent deterministic state machines, DAG/cyclic graph evaluator, and fixed rule tables).  
\- Zero game-engine, 2D vs. 3D, camera-rig, shader, or art-asset specifications.  
\- Strictly grounded in real-world physics, electrical engineering, thermodynamics, and computability theory.  
\- Formatting hygiene: zero em-dashes, zero en-dashes, zero middots, zero pipe characters.

## **0\. Executive Design Thesis**

To the inhabitants of the world (and to the player on Act 1 arrival), magic looks and behaves exactly like classic fantasy and isekai rune-circle sorcery: chalk, silver ink, etched stone, or faceted crystal arranged in nested concentric circles filled with traditional glyphs, spoken incantations, glowing arcs, sparks, heat blooms, kinetic pushes, and shimmering wards.

Under the robot player's optical, EM, and thermal sensors, every aesthetic feature of a rune circle turns out to be a deterministic physical implementation of a formal, Turing-complete computational substrate. Magic is not arbitrary wish-fulfillment. It is an ancient, physically embodied computing and energy-transduction medium whose "spells" are merely inherited, memorized executable layouts drawn by locals who have lost the compiler manuals.

This spec closes Refinement Plan findings RUNE-1 (P0: halting, instruction set, gas/thermal cap), RUNE-2 (P1: Faraday coupling numbers, bit-flip model, scrubbing, protected firmware invariant), and RUNE-3 (P1: electric vs. mana relay hop, rock attenuation, and checkpoint-poisoning rules).

## **1\. Surface Layer (Classic Fantasy and Isekai Feel)**

### **1.1 How Locals Draw, Speak, and Cast**

Locals treat magic as an artisanal craft learned by apprenticeship and rote copying:  
\- Single-purpose glyphs ("words of power"): Traditional pictographs learned as atomic meanings such as Ignite, Push, Lantern, Seal, Anchor, Mending, Sense, and Bind. Locals rarely ask why two glyphs share a stem or curved tail.  
\- Nested concentric rings: Spells are drawn from the outside in or inside out: an Outer Ward Ring (contains the spell so it does not scorch the caster), a Middle Form Ring (shapes the effect: sphere, cone, tether, wall), and an Inner Heart Ring (holds the focal crystal or primary glyph).  
\- Chant timing (acoustic clocking): Apprentice mages recite rhymed verses or tap a wooden staff at a steady cadence. In folk lore, "the circle listens to the singer's breath." If a chant speeds up too fast, the chalk smokes; if it stalls, the light dies.  
\- Gesture and ignition: Touching the rim with a damp finger, a flint spark, or a blood-drop/saline dab completes the path and triggers the circle with a visible flash, hum, or thermal bloom.

### **1.2 Physical Mediums (Ink, Chalk, Metal, Crystal)**

Every material locals use maps directly to a deterministic physical property:  
\- Crushed Limestone Chalk: Cheap, porous, erasable, low conductivity. High attenuation per centimeter, cracks easily under thermal stress. Used by beginners for small Lantern or Hearth circles.  
\- Charcoal and Resin Ink: Moderate conductivity, flexible on parchment or hides. Can hold finer glyph density than chalk, but scorches irreversibly above 180 C \[plausible uncited thermal onset bound, below dry-paper autoignition; DT-GRAD-B01\].  
\- Silver-Salt and Copper-Leaf Ink: High conductivity, low attenuation. Standard for guild scrolls, wards, and permanent town lamps. Attracts moisture corrosion if unsealed.  
\- Etched Basalt / Carved Slate: Durable stationary channel filled with brine, iron filings, or silver paste. High thermal mass; resists burnout for long-running village wells and forge heaters.  
\- Faceted Mana-Quartz (Aether Crystal): Low-leakage dielectric and piezoelectric resonator. Serves as the focal stone in high-tier circles. Holds residual charge even after the outer chalk is wiped clean.

### **1.3 Visible Physical Effects (Observable First-Layer Feedback)**

Every cast produces physically grounded outputs that double as diagnostics before the player ever unlocks formal analysis:  
\- Heat (thermal radiation and conduction): Faint shimmer, rising convection plumes, melting frost, charred parchment edges.  
\- Light (blackbody or fluorescence): Narrow-band glow indicating carrier frequency (amber \= low-frequency thermal, pale blue \= high-frequency discharge, violet \= overdriven unstable harmonic).  
\- Force (acoustic pressure wave, Lorentz/dielectric push, or rapid gas expansion): Dust ring displacement, snapping hair/foliage, measurable recoil against the circle's stone substrate.  
\- Shield / Ward (deflective field): Localized air ionization, high-pitch hum, static hair lift, bending of light or slow debris deflection (never absolute invincibility; absorbs energy up to substrate thermal limit).  
\- Acoustic Signature (dB): Every active circle emits audible hum or crackle proportional to power throughput and substrate arcing, attracting nearby predators and guardians.

### **1.4 Why Locals Never Realized It Is Programmable**

\- Guild secrecy and cargo-cult copying: Copying a master's scroll verbatim works; changing one stroke usually causes a fizzle or wrist burn, reinforcing taboo against "mutating the sacred script."  
\- Loss of the base notation: The ancient builders etched the formal specification into multi-layer basalt slabs eroded into "patched-over ruins" (Frieren seed).  
\- Biological sensor limits: Humans cannot see 10 ns phase pulses, measure micro-ohm leakage, or observe MHz parasitic induction between rings. A dormant robot equipped with optical scanning, thermistors, and EM probes can.

## **2\. Discovered Formal Layer (Under-the-Hood Turing Completeness)**

### **2.1 Core Energy and Unit Conversion Standard**

To keep Lanes A, B, C, and D mathematically unified, all mana quantities map to SI-anchored units:  
\- 1 MU (Mana Unit) \= 1.0 Joule (J) of usable energy transduced at ideal efficiency (eta \= 1.0).  
\- Ambient Mana Field Flux Density Unit: MF/m^3 (replaces ambiguous mU/m^3; cumulative exposure in MF-s). Reference coupling proxy inside legacy equations: 1 MF/m^3 \= 0.5 mT-eq.  
\- Practical circle efficiency eta ranges from 0.12 (crude limestone chalk) to 0.88 (cryo-cooled silver-etched quartz).  
\- Waste energy is strictly conserved: Q\_waste \= E\_input \* (1.0 \- eta), dissipated directly into the substrate and surrounding air as thermal energy (Joules \-\> delta T in Celsius via substrate heat capacity C\_th).  
\- 1 Wh (electric battery) \= 3,600 J \= 3,600 MU theoretical maximum.  
\- Execution time is quantized in discrete deterministic simulation ticks: 1 tick \= 10 ms (100 Hz base engine clock). A circle's actual local clock rate depends on its medium and radius.

### **2.2 Formal Grammar Mapping: Circle Geometry to Computation**

Every scanned rune circle parses deterministically into a directed multigraph G \= (R, N, E, M) where:  
\- R \= set of concentric rings (scopes and loop boundaries)  
\- N \= set of glyph nodes placed on ring perimeters or hubs (operators, registers, I/O ports)  
\- E \= set of arc segments and cross-lines (buses, signal routes, conditional bridges)  
\- M \= physical substrate tuple (material\_id, purity\_p in \[0.1, 1.0\], radius\_m, trace\_width\_mm, ambient\_temp\_C, seal\_rating)

Exact structural mapping:

1\. Ring Topology \= Scope, Closure, and Loop Control  
\- Closed Single Ring (topological winding number W \= 1): Defines a lexical scope. Energy circulates continuously along the arc until a drain/sink empties it or a breaker interrupts it.  
\- Nested Concentric Rings (r\_outer \> r\_inner): Hierarchical call scopes. An outer ring supplies power, boundary conditions, and exception containment (grounding/damping) to inner rings. If an inner ring overheats, it ruptures into the outer ring's thermal sink before harming the caster.  
\- Spiral Ring (broken radial closure, r(theta) decreasing monotonically): Bounded countdown loop or FIFO delay line. Number of turns equals fixed iteration count N\_iter. No infinite loop possible without a radial return bridge.  
\- Figure-Eight / Moebius Bridge: Feedback loop coupling two rings out of phase (even/odd alternation), producing flip-flop oscillation or cyclic iteration.

2\. Arc Segments and Nodes \= Operators, Registers/Latches, and Routing  
\- Pure Arc Segment (unmarked trace): Directional wire/bus carrying integer or fixed-point Q16.16 mana-potential tokens. Directionality is enforced by asymmetrical bevels or tiny serif barbs ("ornamental flourishes" in local lore).  
\- Glyph Node (2-port or 3-port symbol on a ring): Deterministic primitive operator. Examples:  
\- ADD / SUB (summing junction of two entering arcs)  
\- MUL / SCALE (proportional choke/amplifier wedge)  
\- SHIFT / DELAY (helical micro-coil on the arc)  
\- NOT / INVERT (half-wave phase flipper glyph)  
\- CMP (comparator notch comparing two incoming arc potentials)  
\- TRANSDUCE (output sink converting MU into Heat, Light, Kinetic Impulse, EM Pulse, or Mana Field)  
\- SENSE (input port reading local temperature, magnetic field, mass load, or acoustic pressure)  
\- Mana Capacitor / Latch Node (enclosed teardrop or dual-plate crystal node): Stateful memory cell holding one discrete value (1 byte to 1 word depending on crystal volume). Retains state between ticks with exponential leakage: V(t+1) \= V(t) \* (1 \- lambda\_leak), where lambda\_leak decreases with purity\_p and crystal quality.  
\- Bus Split / Fan-Out Node (trident glyph): Copies a signal to k outgoing arcs, dividing available energy per arc by k unless boosted by a downstream supply ring.

3\. Cross-Lines and Intersections \= Conditionals, Gates, Branching, and Triggers  
\- Orthogonal Crossing (clean 90-degree X with insulated gap dot): Non-interacting wire overpass. Zero coupling.  
\- Soldered Junction (solid dot at intersection): Wired merge (logical OR / analog current sum).  
\- Chord Line (straight line cutting across a ring between two perimeter nodes): Conditional branch / gate or early return jump.  
\- Gate Variant A (AND / Coincidence Gate): Fires only when both endpoint arcs hold potential \>= threshold theta in the same tick.  
\- Gate Variant B (XOR / Interference Gate): Two arcs meeting at 180-degree opposite phase cancel cleanly; single arrival passes.  
\- Gate Variant C (IF-ELSE Splitter): Comparator chord routes token along Path T if (A \>= B), else along Path F.  
\- Trigger Glyph (radial spike touching the outer rim): External interrupt line. Responds to physical touch, acoustic chant pulse, thermal threshold, or external EM/mana spike.

4\. Medium Purity and Radius \= Clock Rate, Attenuation, Leakage, and Thermal Waste  
\- Local Clock Frequency (f\_clock, Hz): Governed by round-trip propagation time around the ring circumference (2 \* pi \* r) and medium phase velocity v\_p:  
f\_clock \= min(100 Hz global cap, floor(v\_p / (2 \* pi \* r)) \* purity\_p)  
Larger radius rings run slower but support higher spatial node density and better heat dissipation; compact high-purity rings run hotter and faster.  
\- Attenuation per Meter (alpha, dB/m):  
\- Chalk: 18.0 dB/m  
\- Charcoal-resin ink: 6.5 dB/m  
\- Silver-copper ink: 0.9 dB/m  
\- Brine-filled basalt channel: 2.2 dB/m  
\- Mana-quartz waveguide: 0.08 dB/m  
\- Leakage Rate (lambda\_leak per tick):  
\- Chalk: 0.14 per tick (loses memory within 20 ticks nominal)  
\- Charcoal ink: 0.04 per tick  
\- Silver ink: 0.008 per tick  
\- Faceted quartz latch: 0.0002 per tick (persists for minutes/hours unpowered)  
\- Thermal Waste & Breakdown Temperature (T\_max):  
\- Chalk: T\_max \= 120 C (spalls and powders)  
\- Parchment \+ resin ink: T\_max \= 180 C (ignites/chars) \[plausible uncited thermal onset bound; DT-GRAD-B01\]  
\- Silver-copper ink on stone: T\_max \= 420 C (oxidizes/delaminates)  
\- Basalt \+ brine: T\_max \= 95 C (boils off brine, breaking continuity)  
\- Mana-quartz: T\_max \= 680 C (thermal shock fracture if dT/dt \> 40 C/s)

### **2.3 Canonical Minimal Instruction Set (Bounded Execution Grammar)**

Every parsed circle executes on a deterministic register-and-bus virtual machine (the "Rune VM") with zero dynamic heap allocation and zero runtime LLM involvement:  
\- OP\_NOP (0x00): Spacer / phase alignment (cost: 0.2 MU, 1 tick)  
\- OP\_LOAD (0x01): Read sensor port or constant literal into latch (cost: 0.5 MU, 1 tick)  
\- OP\_STORE (0x02): Write bus value into capacitor latch (cost: 0.8 MU, 1 tick)  
\- OP\_ADD / OP\_SUB (0x03 / 0x04): Fixed-point arithmetic mod 2^16 (cost: 1.0 MU, 1 tick)  
\- OP\_CMP (0x05): Emit boolean flag (LT, EQ, GT) onto chord gate (cost: 1.2 MU, 1 tick)  
\- OP\_BR (0x06): Conditional chord jump based on CMP flag (cost: 1.0 MU, 1 tick)  
\- OP\_LOGIC (0x07): Bitwise/Boolean AND, OR, XOR, NOT (cost: 0.6 MU, 1 tick)  
\- OP\_CALL\_SCOPE (0x08): Pass token into nested inner ring (max stack depth \= 8\) (cost: 1.5 MU, 1 tick)  
\- OP\_RET\_SCOPE (0x09): Return token from inner ring to outer sink (cost: 1.0 MU, 1 tick)  
\- OP\_EMIT\_HEAT (0x10): Convert MU to thermal output (efficiency eta)  
\- OP\_EMIT\_LIGHT (0x11): Convert MU to optical lumens / wavelength band  
\- OP\_EMIT\_FORCE (0x12): Convert MU to directional impulse (p \= sqrt(2\*m\*E\_eff))  
\- OP\_EMIT\_FIELD (0x13): Convert MU to localized EM/mana shield or jammer  
\- OP\_TX\_RELAY (0x14): Modulate payload packet onto mana relay channel  
\- OP\_FAULT\_DUMP (0xFF): Controlled thermal/ground dump into outer containment ring

### **2.4 Turing-Completeness Proof Sketch**

Theorem: The unbounded idealization of the Rune-Circle grammar (arbitrary radius, zero leakage, unlimited crystal latches, unlimited energy supply) is Turing complete.

Proof sketch (by simulation of a 2-counter Minsky Machine, which is Turing complete):  
1\. State Storage (Unbounded Counters): Each mana-capacitor latch node stores a non-negative integer counter C\_i (incremented via OP\_ADD with literal 1, decremented via OP\_SUB with literal 1). Because the grammar permits arbitrarily many nested or adjacent coupled rings, we instantiate registers C\_1, C\_2, and finite-state program counter PC.  
2\. Conditional Zero-Test and Branching: An OP\_CMP node checks whether C\_i \== 0 and drives an IF-ELSE chord line (OP\_BR). If zero, execution routes along chord T to state q\_z; if non-zero, it decrements C\_i and routes along chord F to state q\_nz.  
3\. Unbounded Cyclic Composition: A closed outer ring (winding number W \= 1\) feeds the output of each state-transition sub-ring back into the PC selector hub, enabling arbitrary iteration until a designated halt sink (OP\_RET\_SCOPE to terminal OP\_EMIT\_LIGHT or OP\_FAULT\_DUMP) is reached.  
4\. Conclusion: Having finite state control, two mutable counters, conditional zero-branching, and cyclic composition, the ideal Rune-Circle grammar simulates any Minsky Machine and therefore any Turing Machine.

### **2.5 Bounded Execution Safeguards (Closing RUNE-1 P0)**

In actual gameplay, physical reality strictly bounds the ideal Turing machine so that runaway loops, fork-bombs, or malformed player/enemy circles NEVER hang, crash, or soft-lock the deterministic game loop:

1\. Hard Gas / Op-Budget Cap ("Mana Gas"):  
\- Every circle invocation receives a finite gas budget G\_max \= min(G\_substrate, floor(E\_available / 0.2 MU), G\_global\_tick\_cap).  
\- Default G\_global\_tick\_cap \= 256 executed node ops per circle per 10 ms tick, and 1,024 active ops across the entire local scene chunk per tick.  
\- Each executed node decrements G\_remaining by its op cost. Reaching G\_remaining \= 0 forces immediate deterministic halt with fault code RUNE\_ERR\_GAS\_EXHAUSTED (fizzle).

2\. Thermal Trip & Ink Burnout:  
\- Every op deposits Q\_waste into the substrate thermal node T\_sub.  
\- If T\_sub \>= 0.85 \* T\_max: warning state (visible orange glow, smoke wisps, acoustic crackle \+15 dB, clock rate throttles by 50 percent).  
\- If T\_sub \>= T\_max: physical failure. Chalk cracks and breaks the ring circuit; parchment ink chars/ignites; brine boils out of basalt; quartz fractures. Once an arc is broken, execution ceases permanently until physically repaired or redrawn.

3\. Stack & Fan-Out Limits:  
\- Maximum nested ring call depth \= 8 (exceeding triggers RUNE\_ERR\_STACK\_OVERFLOW, dumping charge violently into the outermost ring).  
\- Maximum fan-out per trident split \= 4 (prevents exponential energy-free fork bombs).

4\. Pre-Bench Simulation Harness (Data-Center Pod):  
\- Before field deployment, the player can dock and test any scanned or drafted circle inside the pod's deterministic Rune Bench simulator.  
\- The bench runs with virtualized gas and displays exact step count, peak T\_sub, estimated dB, total MU draw, and whether the circuit halts cleanly, stalls, or melts its substrate. Zero runtime LLM is used; it executes the exact same deterministic Rune VM used in the world.

## **3\. Electric-vs-Mana Coupling Rules (Closing RUNE-2 and RUNE-3 P1)**

### **3.1 Deterministic Interaction Matrix**

Mana fields carry dual-band spectral components coupled with local thermal/dielectric gradients: (1) High-Frequency E-Field Band (400 MHz to 40 GHz), the primary driver of PCB/logic bit-flip coupling (lambda\_bf), shielded to \>85 dB by thin conductive aluminum Faraday enclosures and honeycomb vents (\<0.4 mm aperture); and (2) Low-Frequency Induction Band (50 Hz to 1 kHz, nominal 100 Hz reference), which couples magnetically into unshielded copper coils (power harvesting, inductive relays, piezo-rectifiers) and is NOT attenuated by thin RF foil (6.6 mm nominal copper skin depth at 100 Hz), requiring mass-accounted high-permeability mu-metal or ferrite sleeve liners. Interaction between electric hardware (copper traces, Li-ion packs, silicon/PCB buses, brushless motors) and active mana fields follows strict deterministic formulas:

\- Conductive Copper Traces / PCB Buses:  
\- Unshielded electric traces pick up induced voltage V\_ind proportional to mana field strength B\_m (measured in mT-equivalent) and frequency overlap:  
V\_ind \= k\_c \* B\_m \* (f\_mana / 100 Hz) \* loop\_area\_cm2  
\- Effect below 1.5 V transient: sensor jitter (Gaussian-free deterministic LFSR noise injected into readings).  
\- Effect between 1.5 V and 5.0 V: communication CRC errors and occasional bit-flips.  
\- Effect above 5.0 V: brownout watchdog reset or latched I/O fault (recoverable via hard reboot or bench repair).

\- Li-ion Battery Packs (UN 38.3 matched cells):  
\- High ambient mana fields cause parasitic eddy heating and capacitive bleed:  
P\_bleed \= 0.004 \* (B\_m)^2 watts (capped at 45 W continuous external induction).  
\- Thermal runaway check: if ambient \+ self-heating \+ P\_bleed pushes pack temperature past 60 C, BMS trips a deterministic protective disconnect (chassis immobilizes for cool-down unless overridden).

\- Actuators (Electric vs. Mana-Coupled):  
\- Pure Electric Mode: Torque multiplier \= 1.0x. Faraday cage stays closed (\>85 dB attenuation across 400 MHz to 40 GHz). Zero mana-corruption risk.  
\- Hybrid Mana-Boost Mode: Mana-winding overlay injects supplemental field torque. Torque multiplier \= 1.0 \+ 0.35 \* (MU\_rate / 100 W), capped at 2.8x max torque (prevents shearing mechanical gearboxes). Heat rises by \+40 percent; Faraday seal drops from \>85 dB to 18 dB (breaks isolation). \[Owner Determination, DT-GRAD-B01: fictional mana-boost coupling law, no external analogue.\]

\- Faraday Shielding Trade-Offs:  
\- Sealed Enclosure (\>85 dB HF E-field, 400 MHz to 40 GHz): Blocks 99.99 percent of high-frequency E-field logic noise and memory bit-flips (lambda\_bf). Does NOT block 50 Hz to 1 kHz (100 Hz ref) low-frequency magnetic coil induction, which requires separate mass-accounted mu-metal/ferrite sleeve liners on coils and relays. Costs \+12 percent chassis mass (+4.06 kg on 33.8 kg Prime Body \= 37.86 kg shielded dry mass; never subtracted from cargo payload) and reduces passive cooling dissipation by 25 percent (traps internal motor heat). Note: MLI aerogel blankets are Mars thermal insulation only and carry zero EMI shielding penalty when stripped.  
\- Partial / Vented Shield (35 dB): Lighter and cooler, permits high-output actuators without throttling, but exposes sensors and RAM to corruption inside high-density ruin or guardian zones.  
\- Unshielded (0 dB, e.g., when running active mana relay or mana-boosted arms): Full torque and deep relay range, maximum vulnerability.

\- Capacitive Bleed & Grounding:  
\- Deploying a copper ground spike anchored into damp soil shunts 65 percent of ambient capacitive bleed away from electric buses while Stationary/Braced. Moving breaks the ground spike contact.

### **3.2 Bit-Flip Probability Model & Deterministic Memory Corruption**

No opaque RNG hacks; corruption uses a deterministic seeded PRNG/LFSR driven by exposure accumulation:  
\- Unshielded exposure accumulates Dose D (in Mana-Sieverts equivalent, mSv-m):  
dD/dt \= (B\_m \* atten\_factor) \* (1.0 if shield\_open else 10^(-shield\_dB / 20.0))  
\- Effective bit-flip hazard rate per second (lambda\_bf):  
\- Shielded (\>85 dB), B\_m \<= 50: lambda\_bf \= 0.000000 (safe)  
\- Unshielded, B\_m \= 10 (ambient ruin): lambda\_bf \= 0.002 flips/sec per MB exposed RAM  
\- Unshielded, B\_m \= 50 (active spell radius): lambda\_bf \= 0.05 flips/sec per MB exposed RAM  
\- Unshielded, B\_m \= 200 (guardian pulse / Demon-Lord attack): lambda\_bf \= 0.85 flips/sec per MB exposed RAM  
\- Severity Separation (Harmless Glitch vs. Control-Loop Hijack):  
\- Tier 1 (Telemetry Glitch, 1 to 2 flips in non-critical buffer): Sensor label drift, HUD numeric flicker, confidence score drops by \-0.05, checksum mismatch warning logged.  
\- Tier 2 (Planner Degradation, 3 to 6 flips in cached map/path RAM): Local waypoint offsets drift by 0.5 to 2.0 m; cached subagent asks for re-sync or pauses.  
\- Tier 3 (Control-Loop Hijack, \>6 flips inside active execution register OR targeted resonance injection): Uncommanded actuator twitch, reversed motor polarity for 2 to 8 ticks, or forced transmit beacon flare that alerts patrolling units.

### **3.3 Protected Firmware Partition Invariant (Hard Rule)**

\- The robot's Self-Preservation Firmware Partition resides in write-protected, ECC-scrubbed, physically Faraday-caged ROM/flash inside the core chassis vault.  
\- Invariant: Zero mana-relay noise, field bit-flips, or enemy spells may silently modify the Protected Firmware Partition.  
\- The ONLY legal state transition that unlocks/deletes this partition is the player's explicit pre-finale Choice 1 decision (per Spec v0.2 Section 6C).

### **3.4 Memory Scrubbing and Reversible Mana-to-Electric Fallback**

\- ECC Scrubbing (Online): Costs 5 percent compute headroom per active tick to correct single-bit errors automatically (SECDED).  
\- Full Cold Scrub (At Dock or Safe Electric Relay): Flushes volatile RAM, reloads verified signed hashes from disk/pod, takes 120 seconds (in-world time) and draws 12 Wh from the dock bus. Clears Tier 1 and Tier 2 corruption permanently.  
\- Reversible Fallback Rule (Always Available): Any hybrid/mana-powered chassis or relay can drop its mana-coupling contactor within 2 ticks (20 ms), re-closing the Faraday shell and returning to pure electric mode. The sole exceptions are physically welded contacts (extreme thermal failure) or active Choice 1 override.

### **3.5 Relay Comparison: Electric vs. Mana (Closing RUNE-3 P1)**

\- Electric Relay (Sub-GHz / 2.4 GHz RF, Faraday-hardened):  
\- Max single-hop range (open line-of-sight): 1,200 m (lightweight field beacon) to 3,000 m (mast).  
\- Rock/rubble attenuation (SubT-grounded): \-25 dB per 10 m dry limestone; drops below receiver floor after 22 m nominal solid rock without repeaters.  
\- Max legal hop count: 4 hops (4.8 km effective max).  
\- Power draw: 4.5 W idle listen, 18 W transmit burst.  
\- Payload: Text telemetry, joint fault codes, coarse position vector, numeric vitals. Zero imagery over single relay burst.  
\- Corruption risk to main thread checkpoint: 0.0 percent (strict CRC-32 \+ cryptographic digest gate).

\- Mana Relay (Resonant Quartz Carrier):  
\- Max single-hop range (open): 12,000 m (10x electric reach).  
\- Rock/rubble attenuation: \-3.2 dB per 10 m limestone (penetrates caves, ruins, and deep basements up to 150 m nominal solid rock).  
\- Max legal hop count: 6 hops (72 km effective max).  
\- Power draw: 2.0 W passive resonance, 32 MU/burst transmit.  
\- Payload: Extended event logs, map chunks, low-res compressed still frames.  
\- Corruption and Poisoning Rule: Packets arriving via mana relay are ALWAYS tagged \`source=mana\_relay\` and placed in a quarantined staging buffer at the data-center pod. They NEVER overwrite the main thread's clean synced checkpoint until verified against deterministic checksums or manually promoted by the player. Corrupted packets degrade confidence labels explicitly (per v0.2 Section 6E) rather than silently poisoning clean state.

### **3.6 Hybrid Electro-Arcane Circuits (Act 2/3 Unlock)**

Once the player decodes both formal rune syntax and dielectric shielding principles, they unlock hybrid couplers:  
\- Opto-Arcane Isolator: Converts an electric LED pulse into an optical trigger for a mana-quartz node (zero conductive bridge, preserves \>85 dB Faraday isolation on the robot side while driving an external rune circle).  
\- Piezo-Mana Harvest Rectifier: Harvests residual vibrations or weak ambient mana bleed into a trickle-charge DC bus (0.5 to 4.0 W, preventing complete stranded zero-Wh soft-locks near ruins).  
\- Controlled Shunt Breaker: A sacrificial copper fuse trace paired with a rune comparator chord; cuts mana boost automatically 1 tick before pack temperature hits 60 C.

## **4\. Progressive Discovery Ladder (Tunic \+ Noita \+ Magicka)**

Zero runtime LLM, zero tutorial text walls. Every discovery stage uses deterministic world clues, visual diagram consistency, and explicit glyph confidence tags (0.0 to 1.0) integrated with the Lane E rumor graph.

### **Stage 1: Ritual Recipe (Act 1 Start, Confidence 0.00 to 0.30)**

\- Player perception: Unintelligible fantasy circles drawn beside scorched stone and ancient campfires. Scanning yields traced arc/ring geometry with unknown glyph tags (\`GLYPH\_07 \[conf: 0.15\]\`).  
\- Actionable mechanic: Exact copy-and-place only. If the player finds an intact chalk Hearth or Lantern diagram and reproduces its geometry using salvaged chalk, it runs identically. One missing tick or smudged arc causes a fizzle.  
\- Deterministic decoding clue: Spatial context matching (e.g., a glyph always appearing inside warm soot-blackened rooms increments hypothesis tag \`THERMAL\_EMIT\`).

### **Stage 2: Swappable Glyph (Act 1 Mid, Confidence 0.31 to 0.55)**

\- Player perception: Comparing two long-abandoned ruined hearth circles inside Zone 2 reveals 90 percent identical rings with ONE changed inner glyph (Lantern vs. Hearth). Strictly zero active village dwellings or living sapients in Act 1\.  
\- Actionable mechanic: Safe hot-swapping of atomic inner glyphs inside pre-verified outer containment rings (Magicka-style elemental swapping inside a rigid ring chassis).  
\- Deterministic decoding clue: Cross-ruin diffing at the data-center pod highlights invariant outer arcs vs. mutable inner sockets, unlocking labeled socket tags (\`OUTPUT\_PORT\`, \`INPUT\_PORT\`).

### **Stage 3: Chained Pipeline (Act 1 Late / Act 2 Early, Confidence 0.56 to 0.75)**

\- Player perception: Two adjacent circles linked by a tangent chalk line fire in strict sequence (Noita-style left-to-right / outer-to-inner pipeline).  
\- Actionable mechanic: Player can wire Sensor \-\> Comparator \-\> Actuator pipelines (e.g., detect motion \-\> fire light flash; detect heat \-\> open vent ward).  
\- Deterministic decoding clue: Recovering a split dual-ring tablet with directional serif barbs reveals exact signal flow arrows and tick delays (1 tick per hop).

### **Stage 4: Memory and Feedback Latch (Act 2 Mid, Confidence 0.76 to 0.90)**

\- Player perception: Finding a quartz teardrop node inside a ruined door lock that remembers yesterday's chime sequence even with power disconnected.  
\- Actionable mechanic: Player discovers stateful capacitors (OP\_STORE / OP\_LOAD), spiral countdown loops, and figure-eight oscillators. Enables timers, combination locks, automated sentry wards, and self-throttling shields.  
\- Deterministic decoding clue: Oscilloscope-style trace playback on the Rune Bench shows charge decay curve (lambda\_leak) across ticks, exposing the crystal as a capacitor/latch.

### **Stage 5: Reverse-Engineered Compiler and Live Patch (Act 2 Late / Act 3, Confidence 0.91 to 1.00)**

\- Player perception: Comparing an entire ancient bastion's floor array reveals structured modular subroutines, stack frames, calling conventions, and exploitable race conditions in enemy/demon-lord wards.  
\- Actionable mechanic: Full deterministic Rune Bench compilation, macro-packing of verified sub-rings, opto-arcane hybrid isolation, and surgical "live patching" of hostile circles (injecting an opposing-phase chord line or inducing a thermal trip inside an enemy ward).  
\- Deterministic decoding clue: Discovering the First Contact academy's preserved basalt grammar key paired with predecessor unit logs confirms 1.00 confidence across all 14 core opcodes.

## **5\. Catalog of Concrete Spells / Circles (12 Worked Specs)**

Each entry uses uniform units: MU (1 MU \= 1 J), Thermal Waste Q\_waste (J), Execution Latency (ticks at 10 ms/tick), and Substrate Class.

### **Act 1 Basics (Surface Lore / Stage 1 to 2\)**

1\. Hearth Ember (Lantern-Warmth Circle)  
\- Surface Lore Name: Apprentice's Pocket Hearth  
\- Circle Structure: 1 closed chalk ring (r \= 0.15 m), 1 inner OP\_EMIT\_HEAT glyph, finger-touch trigger rim.  
\- Mana Cost: 45 MU total per cycle (eta \= 0.25).  
\- Thermal Waste: 33.75 J direct substrate heating (useful output 11.25 J nominal glow/warmth; warms 1 m radius slowly).  
\- Execution Tick/Latency: 4 ticks (40 ms ignition); burns out passively over 300 ticks (3.0 s per pulse, repeatable while charged).  
\- Failure Mode: Damp chalk arcs unpredictably, popping tiny sparks and leaving unlit half-ring (RUNE\_ERR\_OPEN\_LOOP).  
\- Countermeasure: Wipe chalk dry with cloth; swap substrate to charcoal ink on ceramic tile.

2\. Foxfire Orb (Pathfinder Lantern)  
\- Surface Lore Name: Silver-Wisp Guiding Light  
\- Circle Structure: 1 closed charcoal-ink ring (r \= 0.12 m), OP\_EMIT\_LIGHT node tuned to 520 nm green-amber band, spiral tail (5 turns \= 500 tick hold).  
\- Mana Cost: 120 MU total (eta \= 0.45).  
\- Thermal Waste: 66 J distributed across 500 ticks (low temp rise, safe on parchment).  
\- Execution Tick/Latency: 2 ticks ignition, 500 ticks sustained light.  
\- Failure Mode: High-humidity smudge causes flicker/strobe that increases acoustic hum from 18 dB to 34 dB.  
\- Countermeasure: Seal ink face with pine resin or house behind optical glass cap.

3\. Palm Shove (Minor Force Ward)  
\- Surface Lore Name: Gatekeeper's Gentle Repulse  
\- Circle Structure: 2 concentric chalk/ink rings (r\_out \= 0.30 m, r\_in \= 0.15 m), OP\_SENSE (proximity) chord linked to OP\_EMIT\_FORCE directional wedge.  
\- Mana Cost: 34 MU apprentice default (eta \= 0.35 \-\> 12 J effective kinetic output; imparts 0.84 m/s firm nudge on unshielded 33.8 kg bipedal humanoid Prime Body (ADR-002) or 0.80 m/s on shielded 37.86 kg chassis, rounded from 0.796 m/s). Upgraded high-energy tiers (e.g., 320 MU / 112 J \-\> 2.57 m/s unshielded) are explicitly locked behind braced recoil knockdowns.  
\- Thermal Waste: 22 J at 12 J apprentice default (chalk temperature spikes \+4 C in 3 ticks); 208 J on upgraded braced tier.  
\- Execution Tick/Latency: 3 ticks detect \+ 1 tick discharge (40 ms total).  
\- Failure Mode: Fires off-axis if inner wedge lacks serif alignment, kicking reactive force back into caster's mounting bracket.  
\- Countermeasure: Anchor outriggers/feet before firing; add outer grounding notch.

4\. Salt-Line Alarm (Camp Perimeter Chime)  
\- Surface Lore Name: Watchman's Whisper Thread  
\- Circle Structure: Open perimeter arc (2 to 6 m radius) of crushed salt/iron filings feeding a single basalt junction with OP\_SENSE (continuity break) \+ OP\_EMIT\_LIGHT \+ acoustic ping.  
\- Mana Cost: 18 MU standby draw (leak-compensated) \+ 30 MU alarm burst (eta \= 0.50).  
\- Thermal Waste: 15 J burst (negligible on stone).  
\- Execution Tick/Latency: 1 tick trigger latency upon line severance.  
\- Failure Mode: Small burrowing scavenger or heavy rain bridges/breaks salt line causing false positive.  
\- Countermeasure: Add 2-tick debounce spiral delay before firing the alarm chime.

### **Act 2 Intermediate (Pipelines and Latches / Stage 3 to 4\)**

5\. Ironclad Bell (Kinetic Deflection Dome)  
\- Surface Lore Name: Knight's Buckler of Air  
\- Circle Structure: 2 concentric silver-ink rings (r\_out \= 0.80 m, r\_in \= 0.45 m), OP\_EMIT\_FIELD hemispheric dome with 1 quartz feedback latch stabilizing phase.  
\- Mana Cost: 1,400 MU burst or 280 MU/s sustain (eta \= 0.62).  
\- Thermal Waste: 532 J/burst (heats floor slate \+22 C/s). Deflects low-energy arrows (80 to 135 J) and glancing strikes; saturated by pneumatic breaker blow (\>678 J/blow).  
\- Execution Tick/Latency: 6 ticks (60 ms) to full dome inflation.  
\- Failure Mode: Exceeding absorbed kinetic cap collapses dome into uncontrolled discharge, blinding unshielded optical cameras for 15 ticks and raising EM spike B\_m to 110 mT-eq.  
\- Countermeasure: Trigger dome through opto-arcane isolator; limit sustained load via thermal shunt chord.

6\. Whisper Mirror (Acoustic-to-Mana Relay Drop)  
\- Surface Lore Name: Scholar's Far-Voice Disk  
\- Circle Structure: 2 nested etched slate rings with central faceted quartz (r \= 0.25 m), OP\_SENSE (audio/data) \-\> OP\_STORE latch \-\> OP\_TX\_RELAY burst.  
\- Mana Cost: 640 MU per compressed packet burst (eta \= 0.72).  
\- Thermal Waste: 179 J per burst.  
\- Execution Tick/Latency: 12 ticks encoding \+ propagation across up to 12 km line-of-sight or 150 m rock.  
\- Failure Mode: Ambient mana storm flips bits inside packet payload, triggering checksum mismatch flag at the pod's quarantine buffer.  
\- Countermeasure: Wrap transmitter casing in partial mu-metal sleeve to reduce stray side-lobe noise; force manual hash verification before checkpoint promotion.

7\. Latch-Lock Door Ward (Ruins Combination Seal)  
\- Surface Lore Name: Three-Chime Mason's Gate  
\- Circle Structure: 3 concentric basalt-and-brine rings containing 3 quartz OP\_STORE latches arranged in series, chained via AND chord gates (OP\_LOGIC).  
\- Mana Cost: 220 MU/hr trickled from geothermal vein \+ 80 MU bolt actuator pulse (eta \= 0.68).  
\- Thermal Waste: 25.6 J/pulse.  
\- Execution Tick/Latency: 2 ticks per chime comparison; resets latches automatically after 300 ticks via spiral timeout.  
\- Failure Mode: Brine evaporates if ambient exceeds 95 C, leaving door permanently locked open or shut depending on spring fail-safe.  
\- Countermeasure: Bypass externally by bridging the two outer dry contacts with salvaged copper jumper wire (hardwired logical TRUE).

8\. Ember Lance (Focused Thermal Bore)  
\- Surface Lore Name: Forge-Master's Cutting Needle  
\- Circle Structure: 2 silver-ink rings (r\_out \= 0.40 m, r\_in \= 0.12 m) coupled to a conical quartz lens aperture; OP\_ADD pump loop feeding OP\_EMIT\_HEAT tightly collimated beam.  
\- Mana Cost: 2,800 MU per 1.5 s pulse (eta \= 0.58 \-\> 1,624 J focused thermal cut; slowly penetrates 2 mm mild steel or organic hide, deflects off clean SiC ceramic tile).  
\- Thermal Waste: 1,176 J rejected back into emitter mount (+85 C rise per pulse).  
\- Execution Tick/Latency: 8 ticks capacitor pre-charge \+ 150 ticks continuous beam.  
\- Failure Mode: Repeat firing without cool-down fractures quartz lens from thermal shock (dT/dt \> 40 C/s), shattering beam into harmless wide-angle spray.  
\- Countermeasure: Enclose in heat-sink fins; add OP\_CMP thermal abort chord reading substrate thermistor every 5 ticks.

### **Act 3 Advanced & Emergent Exploits (Compiler & Patching / Stage 4 to 5\)**

9\. Phase-Invert Canceler (Live Ward Defusal Exploit)  
\- Surface Lore Name: Silent Needle (unlisted in guild books)  
\- Circle Structure: Portable copper-stylus overlay drawing a half-wave inverter (OP\_LOGIC NOT \+ 180-degree phase shift) chord directly across an active enemy ward ring.  
\- Mana Cost: 520 MU matching pulse (eta \= 0.80).  
\- Thermal Waste: 104 J absorbed cleanly into canceler foil.  
\- Execution Tick/Latency: 2 ticks phase-lock \+ 1 tick destructive interference cancel (drops enemy ward impedance to zero for 40 to 90 ticks).  
\- Failure Mode: Missing the target ward's carrier phase by \>15 degrees causes constructive reinforcement instead, doubling enemy shield output and kicking 3x arc surge into the stylus.  
\- Countermeasure: Always run 5-tick optical/EM phase-scan first before firing inverter pulse; keep Faraday enclosure sealed.

10\. Mana-Gas Fork Bomb (Thermal Denial / Trap Overload)  
\- Surface Lore Name: Over-Fed Ouroboros (banned guild taboo)  
\- Circle Structure: Compact Moebius figure-eight ring with 4-way trident fan-out feeding an unguarded inner OP\_EMIT\_HEAT loop; no spiral counter, no containment chord.  
\- Mana Cost: Substrate-gated. Cheap limestone chalk deterministically spalls at 120 C and caps at 150 J fizzle/smoke flare (95 dB acoustic aggro draw only). Exceeding 150 J (up to 4,500 MU dump in \<1.2 s until G\_max \= 256 ops/tick or T\_sub \>= T\_max) requires scarce silver-ink or faceted mana-quartz substrate. \[Owner Determination, D12: plausible balance cap, no external precedent analogue.\]  
\- Thermal Waste: 3,800 J nominal violent localized heat burst inside 0.5 s (ignites parchment/wood, spalls stone, blinds thermal sensors, generates 95+ dB pop).  
\- Execution Tick/Latency: Hits gas cap or thermal trip inside 15 to 120 ticks.  
\- Failure Mode: Runs completely blind to friend/foe; guaranteed total destruction of the drawn circle substrate and nearby unshielded optics.  
\- Countermeasure: Deploy exclusively via remote expendable chalk trigger or sacrificial UAV drop; never stand within 3 m with unshielded Li-ion packs.

11\. Piezo-Trickle Vampire (Emergency Zero-Wh Recovery Circuit)  
\- Surface Lore Name: Hermit's Dew-Cup  
\- Circle Structure: 1 basalt-and-silver open ring (r \= 0.60 m) coupled to a quartz rectifier and opto-arcane bridge feeding a robot's external DC charging lead.  
\- Mana Cost: 0 MU drawn from player; harvests ambient field B\_m \= 5 to 25 mT-eq (10 to 50 MF/m^3 proxy) into 0.8 to 3.8 W trickle charge (2,880 to 13,680 J/hr). Hard Anti-Exploit Caps: 10 m regional flux-depletion exclusion radius per ring, 4.0 W maximum per outpost/camp bus ceiling, and parallel daisy-chain \>12 W triggers deterministic shunt overheat trip. \[Owner Determination, D11: plausible balance cap, no external precedent analogue.\]  
\- Thermal Waste: Minimal (\<1.2 W; passive air cooling suffices).  
\- Execution Tick/Latency: Continuous passive harvest; 100 ms rectifier settle.  
\- Failure Mode: Leaving the harvest lead plugged in during an active guardian pulse (B\_m \> 150\) overloads rectifier diodes and injects Tier 2 bit-flips unless shunt breaker is wired.  
\- Countermeasure: Always pair with a Controlled Shunt Breaker chord set to trip at 18 V.

12\. Sub-Ring Compiler Macro ("Pocket Bastion" Relay-Ward)  
\- Surface Lore Name: Seven-Seal Archivist's Anchor  
\- Circle Structure: Hierarchical 4-depth nested silver-and-quartz array combining Salt-Line Alarm (sense), Whisper Mirror (mana relay tx), Ironclad Bell (auto-deflect on impact), and Shunt Breaker (thermal auto-abort).  
\- Mana Cost: 45 MU/s idle \+ up to 2,100 MU dynamic spike (eta \= 0.78).  
\- Thermal Waste: Self-managed; auto-sheds load at 0.82 \* T\_max before hitting burnout.  
\- Execution Tick/Latency: 1 tick sensor poll, 4 tick defense response, 12 tick relay alert burst.  
\- Failure Mode: High complexity hits 180 of 256 allowed ops/tick during concurrent attack \+ transmit; exceeding cap causes temporary silent drop of lowest-priority inner ring (relay alert dropped first).  
\- Countermeasure: Assign explicit ring priority flags via outer serif ordering; keep spare quartz latches pre-charged on an auxiliary ring.

## **6\. Set-Based Candidate Comparison (MAP-Elites Niche Fitness)**

Per the Refinement Plan, two candidate rune-architecture designs were evaluated before selecting the recommended baseline above:

\- Candidate B1 (Pure Continuous Analog Circuits): Real-time continuous differential equations for mana current, voltage, and harmonic resonance across freehand geometries.  
\- Niche wins: Real-World Physics Fidelity (Very High), emergent weirdness.  
\- Niche losses: Soft-Lock and Deadlock Safety (Poor \- chaotic blowups hard to verify formally), Player Readability (Low \- freehand geometry errors punish players unfairly), Determinism across CPU architectures (Fragile floating-point drift).

\- Candidate B2 (Selected Baseline: Discrete Graph \+ Bounded Rune VM with Physical Substrate Coupling): Classic rune circles parse cleanly to a discrete graph G \= (R, N, E, M) executing fixed-point Q16.16 opcodes under hard gas, stack, and thermal caps.  
\- Niche wins: Soft-Lock and Deadlock Safety (Strict guarantee via G\_max \+ T\_max), Non-LLM Determinism (Bit-exact across runs), Player Readability (Discrete glyph diffs \+ confidence tags), Narrative-Mechanics Coupling (Directly models "lost manual / discovered computer"), Modularity (Clean interfaces to Lanes A, C, D, E).  
\- Accepted trade-off: Slightly less continuous freeform chaos than pure analog PDE simulation; mitigated by substrate physics curves (alpha, lambda\_leak, T\_max, B\_m).

## **7\. Seed Provenance, Core vs. Optional Tags, and Critic Risks**

### **7.1 Seed-Provenance Matrix (Lane B Pins)**

\- Dormant Thread v0.1 / v0.2 Core: Dual-power Faraday isolation trade-off, Turing-complete magic research concept, data-center bench simulation, zero runtime LLM, non-poisoning relay diagnostics.  
\- Noita (deterministic pipeline seed): Composable chained rune-circuit nodes (input \-\> condition \-\> actuator/sink) testable safely prior to field execution.  
\- Tunic (visual context discovery seed): Progressive glyph decoding from diagram context with explicit confidence labels (0.0 to 1.0) and zero tutorial text walls.  
\- Magicka (surface tactile swap seed): Immediate intuitive swapping of atomic glyphs inside stable containment rings yielding physical, comedic, or dangerous mismatches.  
\- Frieren (layered patched ruins seed): Ancient ruins and village lore preserving working recipes whose original formal meaning has eroded.  
\- Real-World Electrical / Computability Seeds: Minsky 2-counter machine proof (Turing completeness), Ethereum-style deterministic gas cap (halting guarantee), Faraday Defense \>85 dB shielding (400 MHz to 40 GHz), UN 38.3 Li-ion 60 C thermal BMS cutoff, SECDED ECC memory scrubbing, CMU SubT rock radio attenuation physics, RC capacitor decay (lambda\_leak).

### **7.2 Core vs. Optional Ledger (Lane B Scope)**

CORE (Load-Bearing Spine \- required for v0.3 promotion):  
\- Surface-layer classic fantasy circle aesthetic mapping directly to formal graph G \= (R, N, E, M).  
\- Bounded Rune VM (14 core opcodes, fixed-point Q16.16, G\_max \= 256 ops/tick, stack depth \= 8, thermal trip T\_max).  
\- Electric-vs-mana coupling formulas (V\_ind, P\_bleed, Faraday \>85 dB vs. 18 dB boost, bit-flip hazard curve).  
\- Protected Firmware Partition invariant (zero silent modification outside explicit Choice 1).  
\- Reversible 2-tick mana-to-electric fallback rule.  
\- Electric vs. mana relay rules (range, rock attenuation, quarantine staging buffer).  
\- 5-stage Discovery Ladder (Recipe \-\> Swap \-\> Pipeline \-\> Latch \-\> Compiler).  
\- Minimum 6 worked Act 1/2/3 circle specs (Hearth Ember, Foxfire Orb, Palm Shove, Ironclad Bell, Whisper Mirror, Phase-Invert Canceler).

OPTIONAL (Modular Plug-In \- clean interface, defer deep content past v0.5):  
\- Extended spell catalog (full 12+ circles, custom macro library persistence across save slots).  
\- Opto-arcane isolator craftable upgrades and advanced multi-hop relay routing protocols.  
\- Hostile automated counter-compiler adaptation (Demon-Lord patching player relays using rule tables).  
\- Visual chalk smudge/humidity weathering simulation beyond binary dry/damp states.

DEFER / CUT (Excluded from Lane B):  
\- Engine selection, 2D vs. 3D circle rendering, shader glow styling, or particle asset pipelines.  
\- Freeform text incantations interpreted by runtime LLM.  
\- Infinite-precision floating-point physics or unbounded player script execution without gas/thermal caps.

### **7.3 Blind Devil's Advocate Critic Risks (Pre-Flagged for Wave 1 Gate)**

These risks are explicitly documented so the 3 independent blind critics can attack them directly:

1\. Risk R-B1 (Critic 1 \- Economy/Deadlock, MITIGATED in v2 \[Owner Determination D11\]): Piezo-Trickle Vampire (Spell \#11) enforces a 10 m regional flux-depletion exclusion radius per ring, a 4.0 W per outpost/camp bus ceiling, and a \>12 W parallel daisy-chain shunt overheat trip so it prevents zero-Wh soft-locks without replacing pod charging.  
2\. Risk R-B2 (Critic 1 \- Exploit Balance, MITIGATED in v2 \[Owner Determination D12\]): Mana-Gas Fork Bomb (Spell \#10) deterministically caps limestone chalk builds at 150 J fizzle/smoke flare (95 dB acoustic aggro draw only). Outputs \>150 J strictly require scarce silver-ink or faceted mana-quartz substrate.  
3\. Risk R-B3 (Critic 2 \- Physics Fidelity, RECONCILED in v2): Ambient flux unit locked to MF/m^3 (1 MF/m^3 \= 0.5 mT-eq proxy); dual-band split separates HF E-field (400 MHz to 40 GHz, \>85 dB Faraday) from LF induction (50 Hz to 1 kHz, 100 Hz ref, mu-metal/ferrite sleeve liners). Shielded Prime Body dry mass is 37.86 kg (+4.06 kg baked in; never subtracted from 8.0 kg continuous safe payload).  
4\. Risk R-B4 (Critic 2 \- Non-LLM Boundary): Ensure Stage 5 "reverse-engineered compiler" never drifts into a mandatory text-coding mini-game that violates Spec v0.2 Non-Goal "No required player scripting \[Proposed\]." Visual node/socket snapping on the Rune Bench must remain 100 percent optional above pre-compiled verified blueprints.  
5\. Risk R-B5 (Critic 3 \- Readability vs. Complexity): Risk of overwhelming casual players with Q16.16 opcodes and dB/m attenuation curves too early. Mitigation: strictly gate all formal metrics behind progressive optical/EM sensor scans (Stage 1 shows only color, hum, heat shimmer, and scorched chalk).  
6\. Risk R-B6 (Critic 3 \- Narrative Integration): Ensure First Contact's academy and village scenes in Lane E/F preserve the exact tension between folk "sacred circle" tradition and the robot's formal compiler analysis (feeds directly into \`earth\_teaching\_balance\`).

## **8\. Cross-Lane Interface Summary**

\- To Lane A (Economy / Power / Thermal): 1 MU \= 1.0 J; ambient flux in MF/m^3 (1 MF/m^3 \= 0.5 mT-eq proxy); waste Q\_waste \= E\_in \* (1 \- eta); Piezo trickle capped at 4.0 W per camp bus with 10 m exclusion radius and \>12 W daisy-chain shunt trip (Owner Determination D11); dock Cold Scrub costs 12 Wh and 120 s.  
\- To Lane C (Chassis / Recovery): Faraday sealed enclosure (HF E-field 400 MHz to 40 GHz, \>85 dB) adds \+12 percent chassis mass (+4.06 kg \-\> 37.86 kg shielded dry mass, never deducted from 8.0 kg safe payload), cuts passive cooling \-25 percent; LF coil induction (50 Hz to 1 kHz, 100 Hz ref) requires separate mass-accounted mu-metal/ferrite sleeve liners; mana-boost torque capped 2.8x, drops HF shielding to 18 dB; contactor fallback takes 2 ticks (20 ms).  
\- To Lane D (Combat / Stealth): Acoustic circle signatures emitted in dB; Palm Shove apprentice default locked at 12 J (0.84 m/s unshielded, 0.80 m/s shielded); Ironclad Bell absorbs \<678 J impulses; Ember Lance penetrates 2 mm mild steel over 1.5 s while deflecting off clean SiC tile; limestone chalk Mana-Gas Fork Bomb caps at 150 J fizzle/smoke flare with 95 dB aggro draw (Owner Determination D12).  
\- To Lane E (Knowledge / First Contact): Glyph confidence runs 0.00 to 1.00 across 5 Discovery Ladder stages; \`source=mana\_relay\` packets downgrade confidence explicitly on checksum mismatch; teaching formal compiler grammar increments \`earth\_teaching\_balance\`.  
\- To Lane F (Narrative / Ending Reachability): Protected Firmware Partition invariant strictly prevents silent corruption; Choice 1 remains the sole legal trigger for Self-Preservation Override.

End of Lane B Specification Draft v2 (Patched 2026-12-25 :20 Fixer Tick; register rows marked implemented-unverified).

## **10\. Batch-Validated Glyph Confirmation and Lifeboat Emergency Modes (v3, \`DT-DISC-F03\` and \`DT-DISC-L04\`)**

Pre-code deterministic engineering specification only (zero runtime LLM). Superseded v2 archived in \`04\_Archive\_Backups/\`.

### **10.1 Provisional Glyph Tags and Batch-Validated Confirmation (\`DT-DISC-F03\`, Audit 6 Card F7)**

\- \*\*Design Goal:\*\* Prevent single-clue trial-and-error brute forcing inside Discovery Stages 1 and 2 while keeping early hypotheses visibly useful in field notes.  
\- \*\*Data Model (deterministic flags, zero LLM):\*\*  
\- Each undeciphered glyph or rune-primitive carries \`glyph\_tag\_state\` in \`{UNSEEN, PROVISIONAL, CONFIRMED}\`.  
\- Player-assigned \`PROVISIONAL\` tags persist freely on chalk diagrams, notebooks, and overlay lenses with zero runtime penalty, displaying a distinct dashed/unverified marker so unverified guesses are never mistaken for locked physics.  
\- \*\*All-or-Nothing Batch Validation Gate:\*\* Promoting a cluster from \`PROVISIONAL\` to \`CONFIRMED\` requires submitting a linked batch of \*\*\`3\` to \`4\` independent clue pairs\*\* (e.g., matching field flux reading, physical inscription geometry, material wear trace, or bench test response) \`\[Owner Determination, DT-DISC-F03\]\`.  
\- \*\*Evaluation Rule:\*\*  
\- If \`100%\` of submitted clue pairs match their ground-truth enum tuples, the entire batch flips atomically to \`CONFIRMED\` and unlocks higher-tier VM assembly templates.  
\- If \`\>= 1\` pair mismatches, \*\*zero partial slot reveals\*\* are returned; instead, only the batch-level state (\`MISMATCH\_DETECTED\`) is flagged alongside a modest assay cooldown (\`+5 min\` bench reset), blocking binary-search elimination of individual slots.  
\- \*\*Anti-Softlock Safety:\*\* Failed batches never destroy raw field clues, physical rubbings, or chalk samples; players can revise \`PROVISIONAL\` guesses and resubmit once the cooldown clears.

### **10.2 Manual Lifeboat Mode and Dual-Threshold Emergency Ceiling Override (\`DT-DISC-L04\`, Audit 12 Cards L5 and L6)**

\- \*\*Provenance Hygiene:\*\* Structural pattern inspired by Audit 12 Seed 2 (Apollo 13 emergency power-down and CO2 band relaxation). Any exact historical spacecraft amperage figures (such as unvetted forum snippet Quora 4.2.2) remain strictly excluded from this spec pending primary \`:40\` source verification. All numeric multipliers below are locked as \`\[Owner Determination, DT-DISC-L04\]\`.  
\- \*\*Manual Lifeboat Mode (One-Third Power Draw Trade):\*\*  
\- Trigger: Explicit player toggle on relay camps, field pods, or shielded rover chassis when battery endurance falls short of nominal return/repair horizon.  
\- Draw Scaling: Cuts controllable non-essential bus load (cabin/bay heating, perimeter floodlights, redundant telemetry polling) to \*\*\`0.333x\` (\`1/3 nominal\`)\*\* nominal baseline draw (extending controllable battery endurance by \*\*\`3.00x\`\*\*).  
\- Coupled Cost (Zero Free Endurance): Active ambient cooling rate drops proportionally toward external temperature; while interior temperature sits below \`+5 C\`, delicate calibration/rune-scribing jobs incur \*\*\`+15%\` error/slip probability\*\* (deterministic seeded check) and operator fatigue/cold-stress accumulator increments \`+1 unit / 15 min\`.  
\- Blackout Tension (Coupled to Lane M/C): Low-power bus cuts non-essential diagnostic indicator lamps unless temporarily pulsed (\`+2.0 W\` burst for \`30 s\`), preventing blind zero-risk toggling.  
\- \*\*Dual-Threshold Emergency Ceiling Override (\`1:2 nominal\` Nominal-to-Emergency Band):\*\*  
\- Nominal safety interlocks trip soft alarms at \`1.0x\` nominal limit (\`T\_nom\`, e.g., \`7.6\` reference units for life-support scrubbers or \`1.0x\` continuous thermal/flux rating).  
\- Manual override elevates the hard shutdown ceiling to \*\*\`2.0x\` nominal (\`T\_emg \= 1.97x\` reference analogue, \`7.6\` to \`15.0\`)\*\* to keep critical life-support or repair bays running through short crisis windows.  
\- \*\*Cumulative Risk Accumulator (Closed Sink):\*\* Every simulated tick spent inside \`(T\_nom, T\_emg\]\` increments \`overband\_wear\_acc \+= (reading \- T\_nom) / (T\_emg \- T\_nom)\` per tick. Crossing \`overband\_wear\_acc \>= 12.0\` triggers mandatory maintenance derate (\`-20%\` capacity until bench rebuild) or acute hazard fault.  
\- Returning reading \`\<= T\_nom\` pauses accumulation but does \*\*not\*\* silently zero existing wear debt (cleared strictly by physical filter swap or bench service).

\- \*\*Revision Note (v3, 2026-12-25, :20 Fixer Tick):\*\* Added Section 10 covering \`DT-DISC-F03\` (batch-validated 3-to-4-clue glyph confirmation) and \`DT-DISC-L04\` (manual 1/3-draw Lifeboat Mode and 2x nominal dual-threshold emergency ceiling override with cumulative wear accumulator). Status: \`implemented-unverified\` pending independent \`:50\` verification.

Revision Note (v4, 2026-12-25, :20 Fixer Tick): Patched DT-GRAD-B01 adding explicit \[Owner Determination\] label to Hybrid Mana-Boost torque law (L193) and noting T\_max \= 180 C parchment/resin ink scorching (L38, L121) as an uncited plausible thermal onset bound. Marked strictly implemented-unverified pending independent :50 verification.

## **11\. Core Input/Verb UX, Save-Load Determinism, and Manifest/Accessibility Contracts (v5, \`DT-SIM-03\`, \`DT-SIM-05\`, \`DT-SIM-07\`)**

Pre-code deterministic engineering specification only (zero runtime LLM, zero game-engine/shader/camera-rig prescriptions, zero hardcoded stop dates). All deadline checks defer strictly to \`DORMANT-THREAD-DEADLINE\` (\`retired-drive-doc\`). Superseded v4 archived in \`04\_Archive\_Backups/\`.

### **11.1 Canonical Player Input Schema, Core Verb Table, and Zero-Tutorial First-60s Diegetic UX (\`DT-SIM-03\`, P0)**

\- \*\*Act 1 Zero-Sapient Invariant:\*\* During Act 1 (\`act\_2\_boundary\_crossed \== false\`), all UX feedback is strictly robotic telemetry, acoustic/EM/thermal diegetic readouts, and physical world cues (zero spoken human dialogue, zero text-box NPC tutorials, zero pop-up modal manuals).  
\- \*\*Canonical Core Verb Table (Pre-Code Logical Actions, Remappable Input Bindings, Deterministic Costs):\*\*  
\- Verb \`VERB\_MOVE\_WALK\` (default \`WASD\` / Left Stick): Nominal bipedal humanoid gait (ADR-002; ADR-002 mass/energy curve retained) at \`1.1 m/s\`. Energy draw \= \`30.4 Wh/km\` (unshielded \`33.8 kg\`) or \`33.3 Wh/km\` (shielded \`37.86 kg\`, flat basalt \`C\_rr \= 0.14\`, \`eta\_drive \= 0.52\`, \`P\_avionics \= 22 W\`). Shielded with \`8.0 kg\` continuous payload \= \`39.2 Wh/km\`; burst \`14.0 kg\` \= \`43.6 Wh/km\`. Acoustic emission \= \`58 dB\` SPL at \`1 m\` (\`52.0 dB\` @ \`2 m\`, \`46.0 dB\` @ \`4 m\`, \`39.9 dB\` @ \`8 m\`, \`33.9 dB\` @ \`16 m\`). Thermal \= baseline \`1.0x\` duty cycle.  
\- Verb \`VERB\_MOVE\_CREEP\` (default \`Shift\` hold / Left Trigger soft): Low-gait stealth crawl at \`0.45 m/s\`. Acoustic emission drops to \`40 dB\` SPL at \`1 m\` (\`-18 dB\` vs. walk), trading lower stride speed and \`+12%\` static-hold \`I^2R\` knee-motor heat accumulation per meter traversed \`\[Owner Determination, DT-SIM-03\]\`.  
\- Verb \`VERB\_INSPECT\_ASSAY\` (default \`E\` / Interact): Triggers optical, EM, and thermal probe sweep (\`1.0 s\` active pulse). Energy \= \`0.04 Wh\` per scan (\`144 J\`); acoustic \= \`34 dB\` servo whirr; writes deterministic sensor reading to local ring buffer (\`64 MB\` Prime Body flash) and flips \`UNSEEN\` glyph tags to inspectable clue slots.  
\- Verb \`VERB\_INTERACT\_MANIPULATE\` (default \`F\` / Primary Tool): Pick up, anchor, plug tether, or scribe chalk glyph. Energy \= \`0.15 Wh\` nominal (\`0.40 Wh\` heavy pry); acoustic \= \`44 dB\` (\`62 dB\` hammer/pry); mass checked against \`8.0 kg\` safe / \`14.0 kg\` burst cap.  
\- Verb \`VERB\_CAST\_RUNE\` (default \`Q\` / Activate Circle): Energizes a drawn rune circle up to medium \`T\_max\` and substrate cap (e.g., Spell \#3 Palm Shove default \`12 J\`, \`0.80 m/s\` recoil on \`37.86 kg\` shielded chassis; Spell \#10 Fork Bomb chalk capped at \`150 J\` fizzle/smoke flare, \`95 dB\` aggro draw). Acoustic \= \`48\` to \`95 dB\`; thermal \= \`1 MU \= 1.0 J\` dissipated per \`efficiency\_loss\`.  
\- Verb \`VERB\_TOGGLE\_FARADAY\_SHIELD\` (default \`R\` / Shield Latch): Switches between Sealed (\`\>85 dB\` HF E-field \`400 MHz\` to \`40 GHz\`, \`-25%\` passive convective cooling derate; LF \`50 Hz\` to \`1 kHz\` coils unshielded without mu-metal liner) and Open/Coupled (enables unshielded mana torque boost / experimentation, raises \`lambda\_bf\` HF bit-flip exposure). Toggle time \= \`1.5 s\`, acoustic \= \`52 dB\` latch snap.  
\- Verb \`VERB\_TOGGLE\_LIFEBOAT\` (default \`L\` / Power Save): Engages Section 10.2 Manual Lifeboat Mode (\`0.333x\` controllable bus draw, \`3.00x\` endurance, \`+15%\` cold delicate-job error rate below \`+5 C\`).  
\- Verb \`VERB\_DOCK\_SCRUB\` (default \`X\` at Pod/Dock): Triggers \`12 Wh\` (\`120 s\` at \`360 W\`) Dock Cold Scrub, clearing accumulated SRAM bit-flip drift and logging checkpoint autosave.  
\- Verb \`VERB\_PAUSE\_READ\` (default \`Tab\` / \`Esc\`): Pauses simulation clock (\`0 W\` tick advance, zero silent battery drain while inspecting field notes, rune diagrams, or manifest).  
\- \*\*Zero-Tutorial First-60s Diegetic UX Contract:\*\*  
\- \`6.95x I^2R\` Thermal Load (Mars \`3.72 m/s^2\` to \`9.81 m/s^2\` static hold): Conveyed without prose via (1) rising amber-to-crimson knee-actuator shimmer, (2) stepped cooling-fan pitch ramp (\`+200 Hz\` per \`10 C\` above \`45 C\`), and (3) chassis vibration pulse when approaching \`65 C\` compute throttle (\`85 C\` hard-halt).  
\- \`8.0 kg\` Safe / \`14.0 kg\` Burst Carry Cap: Conveyed via (1) visible leg-stance crouch compression (\`+4%\` droop above \`8.0 kg\`, \`+10%\` above \`12.0 kg\`), (2) heavy hydraulic groan (\`+6 dB\` above \`8.0 kg\`), and (3) single numeric mass bar (\`mass\_kg / 8.0 \[14.0\]\`) ticking amber-striped between \`8.0\` and \`14.0 kg\` with a \`90 s\` thermal-throttle ring.  
\- \`58 dB\` Acoustic Draw: Conveyed via a concentric radial ground-ripple indicator anchored to footsteps (expanding proportionally to \`6 dB\` per distance doubling: \`58 dB\` \-\> \`40 dB\` at \`8 m\`) paired with a simple analog-needle SPL meter (\`30\` to \`95 dB\`) that pulses red only when exceeding ambient zone noise floor.  
\- First-60s Sequence (Strictly Diegetic, Zero Text Wall): \`0 to 15 s\` boot hum \+ faint amber thermal line on Pod hatch; \`15 to 30 s\` one-step locomotion test emits visible dust puff \+ \`58 dB\` ring \+ \`Wh\` counter tick; \`30 to 45 s\` \`VERB\_INSPECT\_ASSAY\` lights up Pod beacon conduit and loose basalt sample; \`45 to 60 s\` picking up a \`\>8.0 kg\` scrap strut demonstrates leg-droop and amber overload cue before leaving Zone 0\.

### **11.2 Save/Load, Autosave, Determinism PRNG Seed Persistence, and Serialization Contract (\`DT-SIM-05\`, P0)**

\- \*\*Design Invariant:\*\* Saving and reloading at any deterministic tick MUST reproduce identical physics, wear-out debt, RNG rolls, threat states, and narrative flags (\`0\` nondeterministic drift, zero runtime LLM).  
\- \*\*Save Slot Policy:\*\*  
\- \`autosave\_dock\_ring\`: \`3\` rotating slots written automatically on every completed Dock Cold Scrub (\`VERB\_DOCK\_SCRUB\`), zone boundary crossing (\`Z0\`..\`Z7B\`), and \`act\_2\_boundary\_crossed\` flip.  
\- \`manual\_slots\`: \`5\` user-named manual save slots allowed strictly outside active combat/critical thermal lockout (\`core\_temp\_c \< 80 C\` and \`threat\_state \!= HOSTILE\_COMMIT\`).  
\- \`hardcore\_single\_slot\` (optional mode flag): Overwrites 1 rolling dock autosave; disables manual rollback.  
\- \*\*Canonical Serialization Schema (Versioned JSON / Binary Key-Value Contract):\*\*  
\- \`schema\_version\`: Semantic integer (\`save\_v1\`) plus \`canonical\_constants\_hash\` (SHA-256 of active constants lock; mismatch triggers explicit non-destructive migration prompt rather than silent corruption).  
\- \`sim\_clock\_ticks\`: Exact \`64-bit\` integer (\`10 ms\` base ticks, \`100 Hz\`) plus \`zone\_id\` and \`day\_index\` (\`120-day\` seasonal calendar).  
\- \`prng\_state\`: Persistent \`xorshift64\*\` state vector (\`seed\_master\_u64\`, \`state\_u64\`, \`roll\_counter\_u64\`) plus per-subsystem sub-stream counters (\`combat\_ctr\`, \`assay\_ctr\`, \`bitflip\_ctr\`, \`ecology\_ctr\`) so inspecting a rune or opening a menu NEVER shifts unrelated RNG outcomes.  
\- \`chassis\_state\`: \`battery\_wh\` (out of \`564.0 Wh\`), \`dry\_mass\_kg\` (\`33.8\` / \`37.86\`), \`carried\_mass\_kg\`, \`faraday\_sealed\` (\`bool\`), \`mli\_attached\` (\`bool\`), \`core\_temp\_c\`, \`lifeboat\_active\` (\`bool\`), \`overband\_wear\_acc\` (Section 10.2), \`silicon\_fault\_ratio\`, \`nand\_pe\_wear\`, \`bearing\_l10\_used\_pct\`, \`spare\_bodies\_alive\`.  
\- \`rune\_vm\_state\`: \`glyph\_tag\_map\` (\`UNSEEN\`/\`PROVISIONAL\`/\`CONFIRMED\`), active persistent latches (\`latch\_id\`, \`charge\_mu\`, \`leak\_tick\_last\`), active \`assay\_cooldown\_ticks\`, and protected firmware CRC (\`crc32\_fw\`).  
\- \`world\_and\_ledger\_state\`: \`flag\_ledger\` (all canonical booleans/enums including \`act\_2\_boundary\_crossed\`, \`mana\_compute\_origin\`, \`zone\_0\_quarantine\_decoded\`), \`ripple\_ledger\` (6-channel integer deltas), \`threat\_alert\_timers\`, \`degraded\_sector\_nodes\`, and \`irreversible\_commit\_log\` (append-only list of crossed one-way nodes).  
\- \*\*Determinism & Rollback Policy Around Irreversible Choices (e.g., \`N-A1-07\`):\*\*  
\- Pre-Commit Snapshot: Entering an irreversible decision gate (such as \`N-A1-07\` irreversible core/beacon commit or Zone 7B emergency scuttle) automatically writes a labeled \`pre\_commit\_autosave\` slot BEFORE evaluation, accompanied by a clear two-step diegetic confirmation hold (\`2.0 s\` press-and-hold).  
\- No Save-Scum Partial Reveals: In \`DT-DISC-F03\` batch validation and hazard disassembly DAGs, RNG sub-stream counters persist with the save snapshot; reloading the same pre-commit slot and repeating the exact same action produces the \*\*exact same deterministic outcome\*\*.  
\- Rollback Transparency: Standard mode allows reloading \`pre\_commit\_autosave\` to choose a different branch before committing; Hardcore mode disables \`pre\_commit\_autosave\` rollback while preserving \`irreversible\_commit\_log\` auditability.

### **11.3 Pre-Code Manifest UX, Audio/Foley Cue Table, and Accessibility Baseline (\`DT-SIM-07\`, P2)**

\- \*\*Pre-Code Manifest UX (\`8.0 kg\` Standard / \`14.0 kg\` Overload & \`H-CRIT-5\` Byproduct Clutter):\*\*  
\- Three-Band Load Readout:  
\- \`0.0 to 8.0 kg\` (\`SAFE\_BAND\`): Neutral/cool border, normal gait (\`33.3\` to \`39.2 Wh/km\` shielded), zero thermal penalty.  
\- \`8.01 to 14.0 kg\` (\`OVERLOAD\_BAND\`): Striped amber border \+ numeric \`OVERLOAD\` tag (never color-only), visible \`90 s\` continuous thermal-throttle countdown timer, and acoustic strain warning.  
\- \`\>14.0 kg\` (\`LOCKOUT\_BAND\`): Hard-block pick-up unless tethered to wheeled cart/sled/fauna or items dropped into waypoint locker; displays exact excess mass (\`+X.XX kg over cap\`).  
\- \`H-CRIT-5\` Byproduct Clutter Handling:  
\- Crafting/assay outputs tagged \`BYPRODUCT\_MINOR\` (slag, char ash, spent limestone chalk, empty blister casings) auto-route to a collapsible \`Residual/Scrap\` drawer (\`collapsed\` by default) separated from active tools, consumables, and mission-critical cores.  
\- Any \`BYPRODUCT\_MINOR\` entry carries a single-action \`Batch Tag: MELT / REFINE / DROP\` toggle (aligning with \`DT-DISC-L05\` sorting bins) so workshop inventories never bury primary salvage beneath clutter rows.  
\- \*\*Deterministic Audio/Foley Cue Table (Pre-Code Acoustic Anchors):\*\*  
\- \`CUE\_FOOTSTEP\_BASALT\`: \`58 dB\` walk / \`40 dB\` creep; crisp dry ceramic-tap transient (\`2 to 5 kHz\`).  
\- \`CUE\_MOTOR\_STRAIN\`: \`+6 dB\` over walk above \`8.0 kg\`; low \`120 to 240 Hz\` harmonic growl scaling linearly with \`I^2R\` load.  
\- \`CUE\_THERMAL\_FAN\`: Continuous hum ramping \`+200 Hz\` per \`10 C\` above \`45 C\`; steady warning chime at \`65 C\` throttle, double-tone cut-out at \`85 C\` halt.  
\- \`CUE\_ASSAY\_PING\`: \`34 dB\`, clean \`1.8 kHz\` narrow-band pulse (\`120 ms\`) on valid scan; flat dull thud on \`MISMATCH\_DETECTED\`.  
\- \`CUE\_FARADAY\_LATCH\`: \`52 dB\` metallic double-snap (\`seal\` \= descending pitch; \`unseal\` \= ascending pitch).  
\- \`CUE\_RUNE\_HUM\`: Steady acoustic resonance locked to circle clock frequency; clipped buzz \+ chalk crackle when approaching substrate \`T\_max\` (\`180 C\` parchment/resin bound).  
\- \`CUE\_FORK\_BOMB\_FIZZLE\`: \`95 dB\` sharp hiss and flare pop (chalk cap \`150 J\`), signaling high aggro draw radius.  
\- \*\*Accessibility Baseline (Mandatory Pre-Code Functional Contract):\*\*  
\- Visual Substitutes for Acoustic Stealth: Every audio cue above carries a paired diegetic visual glyph/ring (\`ripple radius\` \= dB distance, \`arrow chevron\` \= direction, \`waveform icon\` \= cue class: footstep/strain/latch/thermal/rune). Zero gameplay checks require hearing audio.  
\- Colorblind-Safe State Encoding: Never distinguish \`SAFE\` / \`PROVISIONAL\` / \`OVERLOAD\` / \`CRITICAL\` by hue alone. Pair every state with distinct shape/border patterns (\`solid circle\` \= confirmed/safe, \`dashed diamond\` \= provisional/unverified, \`diagonal-stripe triangle\` \= overload/warning, \`double-outline octagon\` \= hard-lock/critical).  
\- Remappable Inputs & Hold-Toggle Options: 100% of Section 11.1 verbs support full key/button remapping, plus optional \`Toggle\` replacements for all \`Hold\` actions (\`VERB\_MOVE\_CREEP\`, \`2.0 s\` irreversible confirmation hold).  
\- Pause-on-Read & Readable Typography Floor: Opening field notes, rune notebooks, or manifest drawers defaults to \`pause\_on\_read \= true\` (zero silent \`22 W\` drain while reading); UI layouts reserve scalable font sizing (\`\>= 100%\` to \`150%\` multiplier) and high-contrast monochrome readout mode.

Revision Note (v5, 2026-12-25, :20 Cluster B Fixer Tick): Added Section 11 covering DT-SIM-03 (P0: canonical input schema, core verb table with Python-verified Wh/dB/heat costs, and zero-tutorial first-60s diegetic UX), DT-SIM-05 (P0: save/load, autosave, xorshift64\* PRNG seed persistence, versioned serialization schema, and pre-commit irreversible rollback rules), and DT-SIM-07 (P2: 8.0/14.0 kg manifest UX, H-CRIT-5 byproduct drawer, audio/foley dB cue table, and accessibility baseline). Zero banned separators; zero runtime LLM; strictly pre-code. Marked strictly implemented-unverified pending independent :50 verification.

## **12\. Signal Ambiguity, Cross-System Synergy Matrix, and Deterministic SVO Reconstruction (v6, \`DT-DISC-P02\`, \`DT-PROG-04\`, \`DT-DISC-H05\`)**

\> Revision Note (v6, 2026-12-25, :20 Cluster B Fixer Tick): Added Section 12 closing the Cluster B slices of \`DT-DISC-P02\` (P2), \`DT-PROG-04\` (P2), and \`DT-DISC-H05\` (P2), plus synced the stale Refinement Plan pointer to canonical Google Doc \`1S11W\_Lu6\_wKZQzNyriqKJeyOaQeFuFmeo-oZCiHLyJY\`. Strictly \`implemented-unverified\` pending :25/:55 Independent Verifier (ed3eeba3) verification. Zero runtime LLM; pre-code only.

### **12.1 Non-Latching Signal Ambiguity, False-Alarm Sanction Cost & Finite-Window Commitment (\`DT-DISC-P02\`, P2, Cluster B Slice)**

Extends Lane B relay contracts so momentary unlatched field spikes are never confused with confirmed fault states, and false-alarm emergency trips carry closed quantitative costs:

\* \*\*Non-Latching Pulse vs. Latched Stateful Alert:\*\*  
\- \`PULSE\_TRANSIENT\` (\`duration\_s \< 1.5 s\`, single-channel spike): Displayed as a fading hollow ring (\`unlatched \= true\`); decays to baseline after \`1.5 s\` without writing persistent fault flags or auto-tripping relays.  
\- \`ALERT\_LATCHED\` (\`duration\_s \>= 1.5 s\` across \`\>= 2\` consecutive ticks OR corroborated on \`\>= 2\` sensor channels): Sets \`relay\_fault\_latched \= true\`, holds visible state until explicit reset (\`VERB\_RESET\_RELAY\`), and records timestamp \+ peak reading in telemetry ring buffer.  
\* \*\*False-Alarm Sanction Ladder (\`false\_alarm\_penalty\_counter\`, integer \`0..5\`, \`\[Owner Determination\]\` B-D2):\*\*

- **False-Alarm Action Triggered on \`PULSE\_TRANSIENT\`**: Breaker-reset spurious trip
  - Energy Cost (\`Wh\`): \`6.0 Wh\`
  - Share of \`564 Wh\` Pack: \`1.06%\`
  - Cooldown (\`s\`): \`120 s\`
  - Persistent State Penalty: \`false\_alarm\_penalty\_counter \+= 1\`; warning log entry
- **False-Alarm Action Triggered on \`PULSE\_TRANSIENT\`**: Faraday emergency purge
  - Energy Cost (\`Wh\`): \`14.0 Wh\`
  - Share of \`564 Wh\` Pack: \`2.48%\`
  - Cooldown (\`s\`): \`240 s\`
  - Persistent State Penalty: \`false\_alarm\_penalty\_counter \+= 1\`; \`-0.05\` Act 2+ station trust
- **False-Alarm Action Triggered on \`PULSE\_TRANSIENT\`**: Full Pod beacon abort (hard)
  - Energy Cost (\`Wh\`): \`28.0 Wh\`
  - Share of \`564 Wh\` Pack: \`4.96%\`
  - Cooldown (\`s\`): \`600 s\`
  - Persistent State Penalty: \`false\_alarm\_penalty\_counter \+= 2\`; \`-0.15\` guild safety standing

\* \*\*Finite-Window Commitment (\`lead\_slot\_cap \= 3\`, \`\[Owner Determination\]\` B-D3):\*\* On Act 2+ ambiguous civic/safety signals, the player holds at most \`3\` active unverified lead slots (\`commit\_window\_s \= 300 s\` simulated window). Committing writes a persistent memory flag (\`signal\_verdict\_id\`) without omniscient truth badges; leaving a slot uncommitted past expiry defaults cleanly to \`UNRESOLVED\_EXPIRED\` (no silent auto-win).

### **12.2 Multiplicative Cross-System Synergy Matrix (\`DT-PROG-04\`, P2, Cluster B Slice)**

Unifies Lane B rune primitives with Lane G chemistry/moisture/conductivity states and Lane H substrate quality via one bounded equation (\`total\_mult \= min(3.00, m\_verb \* m\_env \* m\_tool)\`). Hard ceiling \`\<= 3.00x\` blocks runaway multiplicative stacking (e.g., extreme storm \`1.50\` \* piezo reed \`1.50\` \* faceted quartz \`1.60\` \= \`3.60x\` raw, clamped strictly to \`3.00x\`).

- **Obstacle**: \`RUIN-07\` Counterweight Gate
  - Path 1 (Hardware / Physical): \`70 s\` manual counterweight crank \+ tow winch
  - Path 2 (Rune / EM Synergy): Bounded Rune VM torque-pulse (\`\<= 12 J\` apprentice / \`\<= 150 J\` silver-ink)
  - Path 3 (Chemistry / Environmental): Thermal expansion/wetting slick on rusted pivot (\`-35%\` friction)
  - Cap & Anti-Exploit Check: \`total\_mult \<= 3.00x\`; zero free energy
- **Obstacle**: \`RUIN-09\` Conduit Breach
  - Path 1 (Hardware / Physical): Sealed Faraday enclosure (\`\>85 dB\` HF) \+ spare elastomer sleeve
  - Path 2 (Rune / EM Synergy): Mu-metal sleeve liner for LF \`100 Hz\` coil shunt
  - Path 3 (Chemistry / Environmental): Lime-ash surface plaster (\`N-A1-05\`) sealing acid drip (\`pH 2.1 to 3.4\`)
  - Cap & Anti-Exploit Check: \`total\_mult \<= 3.00x\`; \`200\`-cast quartz re-dope upkeep
- **Obstacle**: \`Zone 4\` Gorge Crossing
  - Path 1 (Hardware / Physical): \`IP67\` Ex-Proof seals \+ thermal boot strap
  - Path 2 (Rune / EM Synergy): Acoustic resonance lure displacing Ridge Stalker (\`\<= 95 dB\` chalk fizzle)
  - Path 3 (Chemistry / Environmental): Wait for dry wind-shift window clearing \`H2S/SO2\` plume density
  - Cap & Anti-Exploit Check: Zero lethal-only lock; stealth bypass preserved
- **Obstacle**: \`Zone 5\` Flooded Causeway
  - Path 1 (Hardware / Physical): High-clearance pontoon / cable-guide ferry rig
  - Path 2 (Rune / EM Synergy): Piezo-rectifier buoy beacon (\`\<= 4.0 W\` per bus cap, \`10 m\` radius)
  - Path 3 (Chemistry / Environmental): Brine-kelp insulating grease coat preventing \`48 V\` DC short-circuit
  - Cap & Anti-Exploit Check: \`4.0 W\` bus cap prevents infinite daisy-chain

Sample bounded synergy checks (Python-verified):  
\- Dry basalt \+ chalk \+ baseline: \`1.00 \* 1.00 \* 1.00 \= 1.00x\` (capped \`1.00x\`).  
\- Wet brine kelp \+ copper-leaf \+ plasma spark: \`1.40 \* 1.35 \* 1.40 \= 2.646x\` (capped \`2.65x\`).  
\- Acid fog \+ unshielded coil \+ bare NBR: \`1.30 \* 1.25 \* 1.50 \= 2.438x\` (capped \`2.44x\`).  
\- Extreme storm \+ piezo reed \+ faceted quartz: \`1.50 \* 1.50 \* 1.60 \= 3.600x\` raw, clamped to \`3.00x\`.

### **12.3 Standardized SVO Tuple Matching (\`H8\`) & Dual-Axis Indexing (\`H9\`) (\`DT-DISC-H05\`, P2, Cluster B Slice)**

Provides 100% deterministic, zero-LLM forensic reconstruction matching for Zone 0 / Zone 2 clues and Act 2+ \`N-S2-02\`:

\* \*\*Standardized SVO Tuple Schema (\`H8\`):\*\* \`(subject\_id, verb\_enum, object\_id)\` where every field pulls from a closed enum registry (zero free-text parsing, zero runtime LLM).  
\- \*\*Multi-Valid Causal Acceptance:\*\* A node puzzle accepts a declared set of physically equivalent valid causal tuples (for example, \`(HEARTH\_ASH, UNDISTURBED\_BY, WIND\_EROSION)\` and \`(IRON\_HINGE, OXIDIZED\_TO, SHALLOW\_SURFACE\_LAYER)\` both satisfy the Zone 2 recent-abandonment check without forcing one rigid wording).  
\* \*\*3rd-Item Brute-Force Edge Case of \`H7\`:\*\* When a player locks \`2\` verified clues in a \`3\`-slot batch validation check and attempts to brute-force the \`3rd\` slot sequentially, \`batch\_validate\` enforces: (a) all-or-nothing feedback (\`MISMATCH\_DETECTED\` gives zero slot-specific green/red reveal), (b) \`+5 min\` simulated analysis cooldown per failed batch, and (c) zero automatic sample loss, eliminating zero-cost guess loops while keeping discovery recoverable.  
\* \*\*Dual-Axis Chronology vs. Discovery Indexing (\`H9\`):\*\* Every journal/log entry stores two distinct integer keys: \`event\_epoch\_day\` (in-world chronological date, unknown \= \`-1\` until dated) and \`discovery\_seq\_id\` (strictly monotonic order found by player). Views can sort independently by either axis without rewriting history or spoiling undated events.

Revision Note (v6, 2026-12-25, :20 Cluster B Fixer Tick): Added Section 12 covering \`DT-DISC-P02\` (P2: non-latching signal ambiguity, false-alarm sanction ladder, finite lead-slot commitment), \`DT-PROG-04\` (P2: \`\<= 3.00x\` capped multiplicative synergy matrix across \`RUIN-07\`, \`RUIN-09\`, Zone 4, Zone 5), and \`DT-DISC-H05\` (P2: \`H8\` SVO tuple matching, \`H7\` 3rd-item brute-force defense, \`H9\` dual-axis indexing). Synced stale Refinement Plan header ID to \`1S11W\_Lu6\_wKZQzNyriqKJeyOaQeFuFmeo-oZCiHLyJY\`. Strictly \`implemented-unverified\` pending :25/:55 Independent Verifier (ed3eeba3) verification.

## **13\. Kishotenketsu Verb Ladder, Pacing Dead-Zone Bounds, and Observer-Presence Feedback (v7, \`DT-PROG-01\`, \`DT-PROG-02\`, \`DT-DISC-H04\`)**

\> Revision Note (v7, 2026-12-25, :20 Cluster B Fixer Tick): Added Section 13 addressing \`DT-PROG-01\` (P1, Cluster B slice), \`DT-PROG-02\` (P1, Cluster B slice), and \`DT-DISC-H04\` (P2, Cluster B slice; Lane I/K slices remain for \`:30\`/\`:35\`), plus \`:10\` polish tagging \`\[Owner Determination\]\` on \`B-D2\` and \`B-D3\` in Section 12.1. All cross-lane Drive IDs remain routed through \`README-INDEX\` (\`retired-drive-doc\`). Zero deletions; pre-code specification only; zero runtime LLM.

### **13.1 4-Step Kishotenketsu Verb-Teaching Table (\`DT-PROG-01\`, P1, All 8 Core Verbs)**

Each core verb follows \*\*Ki\*\* (safe isolated intro), \*\*Sho\*\* (normal cost & repetition), \*\*Ten\*\* (twist / coupled hazard reversal), and \*\*Ketsu\*\* (multi-verb remix mastery) across Zone \`0\` to \`7B\` encounter anchors.

- **Core Player Verb**: \*\*1. \`assay\`\*\* (spectrometry / mass check)
  - Ki (Safe Introduce): \`Z0-E01\` bench calibration on inert basalt core (\`0\` hazard)
  - Sho (Develop / Costed): \`Z1-E03\` ore-vein & slag triage (\`1.5 Wh\` per scan)
  - Ten (Twist / Reversal): \`Z2-E05\` false-positive fungal crust masking acidic core (\`contamination\_flag\`)
  - Ketsu (Remix / Mastery): \`Z6M-E04\` multi-sample batch sorting under storm clock
  - Operating Cost & Failure Mode: \`1.5 Wh\`, \`4 s\`; misread tag causes wasted refining cycle
- **Core Player Verb**: \*\*2. \`relay placement\`\*\* (LF / mesh node)
  - Ki (Safe Introduce): \`Z0-E04\` courtyard line-of-sight hop (\`12 m\`)
  - Sho (Develop / Costed): \`Z1-E06\` cavern corner bounce maintaining comms tether
  - Ten (Twist / Reversal): \`Z4-E02\` wet-rock attenuation cutting range \`40%\`, forcing high-ground mast
  - Ketsu (Remix / Mastery): \`Z7B-E01\` redundant 3-node ring surviving storm dropout
  - Operating Cost & Failure Mode: \`12 W\` TX / \`1.5 W\` idle; dropped hop blanks remote telemetry
- **Core Player Verb**: \*\*3. \`glyph-swap\`\*\* (Rune VM operand substitution)
  - Ki (Safe Introduce): \`Z1-E02\` 2-rune lamp toggle (safe bench, \`0 MF\` spill)
  - Sho (Develop / Costed): \`Z1-E08\` flow-gate threshold swap (deterministic \`opcode\`)
  - Ten (Twist / Reversal): \`Z2-E07\` mismatched unit class triggering \`MISMATCH\_DETECTED\` \+ \`+5 min\` cooldown
  - Ketsu (Remix / Mastery): \`Z5-E06\` live canal-lock sequence chained with sensor relay
  - Operating Cost & Failure Mode: \`\<= 3.00x\` synergy cap; unvalidated batch reverts to prior state
- **Core Player Verb**: \*\*4. \`Faraday vs. mu-metal toggle\`\*\* (dual-band shielding)
  - Ki (Safe Introduce): \`Z0-E06\` RF static baffle test (blocks high-freq noise only)
  - Sho (Develop / Costed): \`Z1-E09\` LF hum coil damping (\`mu-metal\` attenuates eddy heat)
  - Ten (Twist / Reversal): \`Z3-E03\` simultaneous RF surge \+ LF pulse forcing partial compromise
  - Ketsu (Remix / Mastery): \`Z7A-E02\` staged Resonance Storm shield swap under power cap
  - Operating Cost & Failure Mode: Thermal bleed \`0.15x\` on wrong band; breaker trip on sustained overload
- **Core Player Verb**: \*\*5. \`acoustic stealth\`\*\* (signature damping)
  - Ki (Safe Introduce): \`Z1-E04\` quiet crawl past inert scree sensor (\`\<= 8 W\` cap)
  - Sho (Develop / Costed): \`Z2-E02\` throttling rover drive past grazing fauna cone
  - Ten (Twist / Reversal): \`Z4-E05\` storm-gust mask window inverting noise floor (loud wind hides steps)
  - Ketsu (Remix / Mastery): \`Z6M-E07\` silent tow-leg through reactive basin
  - Operating Cost & Failure Mode: Speed drops \`55%\`; spike above \`50 W\` raises alert/attention tier
- **Core Player Verb**: \*\*6. \`winch/tow\`\*\* (tethered mechanical haul)
  - Ki (Safe Introduce): \`Z0-E07\` flat-floor crate pull (\`8.0 kg\` continuous / \`14.0 kg\` burst)
  - Sho (Develop / Costed): \`Z1-E05\` shallow ramp haul syncing anchor tension
  - Ten (Twist / Reversal): \`Z4-E03\` wet-scree slip forcing two-stage relay anchor piton
  - Ketsu (Remix / Mastery): \`Z6M-E03\` ridge recovery hauling stalled carrier under reserve floor
  - Operating Cost & Failure Mode: Cable wear per km; anchor slip drops load to gravity rest
- **Core Player Verb**: \*\*7. \`disassembly DAG\`\*\* (hazard-ordered teardown)
  - Ki (Safe Introduce): \`Z0-E05\` dead beacon housing (2-step safe pry)
  - Sho (Develop / Costed): \`Z1-E07\` coolant-drained relay pod (3-step order)
  - Ten (Twist / Reversal): \`Z5-E04\` live-fuse intact wreck requiring \`remaining\_live\_fuses \== 0\` gate
  - Ketsu (Remix / Mastery): \`Z7B-E03\` pressurized precursor core extraction under timer
  - Operating Cost & Failure Mode: Out-of-order cut voids salvage bin or trips chamber lockout
- **Core Player Verb**: \*\*8. \`hybrid opto-arcane coupling\`\*\* (\`SAL-07\` offload)
  - Ki (Safe Introduce): \`Z2-E08\` read-only optical clock sync (no magic write)
  - Sho (Develop / Costed): \`Z3-E05\` offloading thermal math loop off aging silicon
  - Ten (Twist / Reversal): \`Z5-E05\` storm-induced optical scatter forcing fallback to RAD750 local bus
  - Ketsu (Remix / Mastery): \`Z7B-E05\` full pioneer-branch proof loop inside Faraday sanctuary
  - Operating Cost & Failure Mode: Silicon wear vs. MF drift; \`0\` runtime LLM at all tiers

### **13.2 Reward-Cadence & Pacing Dead-Zone Bounds (\`DT-PROG-02\`, P1, \`\[Owner Determination\]\`)**

Synced to the locked \`564.0 Wh\` nominal pack and \`-15 C\` cold-derated \`383.52 Wh\` usable pack (\`120.0 Wh\` hard return reserve leaves \`263.52 Wh\` active operational budget).

- **Cadence Band**: \*\*Micro loop\*\*
  - Target Window: \`15 to 90 s\`
  - Energy Budget Slice (\`564.0 Wh\` Nominal): \`0.5 to 4.0 Wh\`
  - Expected Player Payoff: Sensor lock, assay chirp, relay link green, glyph validation pulse
  - Hard Anti-Dead-Zone Guardrail: Silent inputs \`\> 5 s\` prohibited; every verb emits deterministic HUD/audio state change
- **Cadence Band**: \*\*Meso loop\*\*
  - Target Window: \`12 to 25 min\`
  - Energy Budget Slice (\`564.0 Wh\` Nominal): \`95.0 to 190.0 Wh\` (\`16.8% to 33.7%\`)
  - Expected Player Payoff: \`1\` clue batch, blueprint fragment, shortcut unlock, or stash deposit
  - Hard Anti-Dead-Zone Guardrail: On \`-15 C\` cold pack (\`263.52 Wh\` op budget), supports \`2.77\` loops (\`95 Wh/loop\`) per sortie
- **Cadence Band**: \*\*Macro Act shift\*\*
  - Target Window: \`150 to 240 min\`
  - Energy Budget Slice (\`564.0 Wh\` Nominal): Multi-sortie (base-buffered)
  - Expected Player Payoff: New mobility tier, Act boundary transit, or pioneer-origin proof step
  - Hard Anti-Dead-Zone Guardrail: Requires at least \`2\` unlocked meso shortcuts prior to Act escalation
- **Cadence Band**: \*\*Dry-spell ceiling\*\*
  - Target Window: \`\<= 18 min\` (\`1,080 s\`)
  - Energy Budget Slice (\`564.0 Wh\` Nominal): \`n/a\` (wall-clock timer)
  - Expected Player Payoff: At least \`1\` new clue, twist, fragment, or state shift before cap
  - Hard Anti-Dead-Zone Guardrail: At \`dry\_spell\_timer\_s \>= 1080\`, emits passive telemetry ping hint (\`0\` magic auto-spoiler)

### **13.3 Observer-Presence Attraction Feedback (\`DT-DISC-H04\`, P2, Card H5, \`\[Owner Determination\]\`)**

Prevents single-base turtling inside unmapped resonance basins via a bounded, deterministic attention scalar (\`basin\_attention\_score\`, range \`0.0\` to \`100.0\`).

\* \*\*Accrual & Decay Rates (per minute inside \`sensor\_mapped \== false\` basin):\*\*  
\* Passive idle (\`\<= 8 W\`, emitters off): \`+1.2/min\` (\`70.8 min\` to \`SATURATION\_LOCK\`).  
\* Active RF / rune emitter: \`+3.5/min\` (\`8.6 min\` to \`DRIFT\_CURIOSITY\`, \`17.1 min\` to \`CONVERGENCE\`, \`24.3 min\` to \`SATURATION\_LOCK\`).  
\* High-draw broadcast (\`\>= 50 W\`): \`+6.0/min\` (\`14.2 min\` to \`SATURATION\_LOCK\`).  
\* Cooling decay (outside basin or \`QUIET\_LOW\_DRAW\` \<= \`8 W\` emitters off): \`-2.5/min\` (\`40.0 min\` full drain from \`100.0\` to \`0.0\`, clamped at \`0.0\`).  
\* \*\*Deterministic Tier Ladder & Coupled Dual-Band Effects:\*\*

- **\`basin\_attention\_score\`**: \`0.0 to 29.9\`
  - State Enum: \`AMBIENT\`
  - Diegetic Warning & Systemic Effect: Baseline MF flux; normal operations
  - Counterplay / Stabilizing Cap: Standard baseline
- **\`basin\_attention\_score\`**: \`30.0 to 59.9\`
  - State Enum: \`DRIFT\_CURIOSITY\`
  - Diegetic Warning & Systemic Effect: Low-freq hum shift \+ compass wobble (\`+/- 4 deg\`)
  - Counterplay / Stabilizing Cap: \`\>= 8.6 min\` warning window before tier jump
- **\`basin\_attention\_score\`**: \`60.0 to 84.9\`
  - State Enum: \`CONVERGENCE\`
  - Diegetic Warning & Systemic Effect: Non-sapient field swarms orbit perimeter; Faraday blocks RF, LF bleeds \`0.15x\` eddy heat
  - Counterplay / Stabilizing Cap: Cut emitters to cool or complete basin scan
- **\`basin\_attention\_score\`**: \`85.0 to 100.0\`
  - State Enum: \`SATURATION\_LOCK\`
  - Diegetic Warning & Systemic Effect: Transient MF storm spike forcing relocation or \`15 min\` \`POD\_SLEEP\_TRICKLE\` cooldown
  - Counterplay / Stabilizing Cap: Hard cap \`100.0\` prevents unbounded damage spiral

\* \*\*Anti-Turtling Resolution:\*\* Completing physical basin mapping (\`sensor\_mapped \= true\`) reduces accrual multipliers permanently to \`0.25x\` in that basin, converting sustained exploration into durable safety rather than rewarding indefinite passive camping.

## **Part II: Merged v8.11 Patch Addendum (Section 14\)**

Dormant Thread: Lane B v8 Patch Addendum (Section 14\)  
Version: v8.11 Addendum (Snapshot 140, 2026-12-26, :20 Systems Fixer Cluster B, base raw v7 retired-drive-doc preserved intact; referencing DORMANT-THREAD-DEADLINE with zero hardcoded stop dates)  
Base File Preserved Intact: LANE-B-RUNE-MAGIC-SPEC.md (v7) (sections 0 through 13.3 untouched; v8 begins at Section 14\)  
Live Drive-ID Registry: README-INDEX  
Deadline Authority: DORMANT-THREAD-DEADLINE  
Constants Lock: CANONICAL-CONSTANTS-AND-ZONE-LOCK  
Register Rows Patched (Strictly implemented-unverified): DT-RIP-CMP-01 (P1, closed-verified by :50 Verify \#13), DT-RIP-COM-01 (P1, closed-verified by :50 Verify \#13), DT-RIP-TIM-01 (P1, Cluster B re-patch from reopened to implemented-unverified), DT-DISC-E02 (P2, Cluster B slice, implemented-unverified)  
Hard Constraints Honored: Pre-code deterministic specification only, zero runtime LLM, zero visuals/audio (Rule G-SCOPE-01), Act 1 strictly zero-sapient, zero hardcoded stop dates, zero deletions.  
Schema Promotion Anchors (Rule G-SCHEMA-SSOT-01): Flagged schemas/storage\_dtn\_policy.schema.json and schemas/sim\_clock\_order.schema.json for typed-schema extraction during codebase promotion.

### **14.1 Latent SEU Checksum Contract, Fault Compute Degradation, and 10 GB Pod Working-Set Eviction (DT-RIP-CMP-01, P1, Cluster B Slice)**

Extends Lane B v7 Sections 3.2 to 3.4 and Section 11.2 so silent data corruption (SDC), compute degradation under fault load, and the 10.0 GB Pod active working-set quota execute with closed, deterministic rules and zero silent corruption of clean checkpoints.

### **14.1.1 Latent SEU & Silent Data Corruption (SDC) Checksum Contract**

\* Chunk Granularity: Every volatile telemetry record, Rune VM bytecode segment, and staged packet is framed in 64 KB blocks carrying a CRC-32 checksum computed on write and verified on read.  
\* Commit-Gate Digest: Promoting any buffer into a synced checkpoint, Dock Cold Scrub snapshot, or Protected Firmware audit log requires a SHA-256 digest match (12 Wh, 120 s Dock Cold Scrub per Section 3.4).  
\* Error Handling Ladder (paired with Section 3.2 lambda\_bf hazard rates):  
1\. Single-bit error (SECDED ECC): Corrected inline at 5% compute headroom cost; increments sdc\_corrected\_count. Zero checkpoint rollback required.  
2\. Double-bit or multi-bit mismatch (CRC-32 / SHA-256 fail): Raises deterministic fault code SDC\_DETECTED\_HALT\_WRITE, freezes write-promotion for that block, tags the block CORRUPT\_QUARANTINED, and falls back to the last verified signed hash inside the active zone.  
3\. Protected Firmware Partition Invariant: Zero SEU or mana-relay errors may alter the protected ROM/flash partition (enforced identically to Section 3.3).  
4\. Precision Caveat (SOURCE-VERIFY-LANE-BK-V8V9-2026-12-25.md C2): Extended Hamming (72,64) SECDED corrects 1-bit errors and detects all 2-bit errors; rare 3-bit or 4-bit burst flips are caught by the 64 KB CRC-32 and commit-gate SHA-256 layer.

### **14.1.2 Fault Compute-Degradation Priority Order (First Shed to Last Preserved)**

When cumulative silicon faults, thermal throttling (core\_temp\_c \>= 65 C), or unrecoverable SDC stalls reduce available compute headroom, the deterministic scheduler sheds workloads strictly in reverse priority order:  
\* Priority 4 (First Shed): Background analytics, historical cosine-score re-indexing, and optional discovery diff summaries.  
\* Priority 3 (Second Shed): Bulk telemetry compression and non-active zone query cache warmups.  
\* Priority 2 (Third Shed): Rune Bench preview simulation throttled from 256 ops/tick to 64 ops/tick (Section 2.5); non-critical sensor polling halved.  
\* Priority 1 (Never Shed): Protected Firmware Partition integrity checks, BMS/thermal runaway protection loops (60 C disconnect, 85 C hard halt), locomotion/actuation safety clamps, and P0 safety telemetry writes.

### **14.1.3 Pod 10.0 GB Active Working-Set Quota & Eviction Policy**

The Pod's 8 TB NVMe RAID serves as Act 2+ read-only deep cold storage. Active indexed working-set RAM/NVMe quota is locked strictly to 10.0 GB (10,240 MB binary MiB) with deterministic fixed partitions (sum \= 10,240 MB, 100.0%):  
Partition ID  
Quota (MB)  
Share (%)  
Eviction Policy  
Expiry / Trigger Threshold  
PINNED\_OS\_FW\_SCHEMA  
1,024  
10.0%  
Non-evictable  
Protected; checksum-locked at boot  
PINNED\_ACTIVE\_ZONE\_STATE  
3,072  
30.0%  
Non-evictable while in zone  
Flushed to cold vault only on zone exit  
LRU\_RECENT\_LOGS\_INDEX  
4,096  
40.0%  
Evict LRU entry to cold vault  
Triggers at 92% partition fill (3,768 MB) or 92% total quota (9,421 MB)  
QUARANTINE\_MANA\_RELAY  
2,048  
20.0%  
Drop oldest unverified packet  
Isolated from main thread; expires at 14 days (56 macro\_world\_tick) or 95% fill (1,946 MB)  
Anti-Exploit & Softlock Invariant: Evicting LRU index entries never deletes canonical cold-vault records or confirmed clue flags; re-querying an evicted entry pays a deterministic cold-read latency penalty (15 s simulated Pod seek, 0.05 Wh draw) rather than causing permanent data loss. \[Owner Determination, DT-RIP-CMP-01: exact partition shares and seek penalties.\]

### **14.2 DTN Store-and-Forward Queue & QoS Priority Drop Policy on 64 MB Ring Buffer (DT-RIP-COM-01, P1, Cluster B Slice)**

Closes the missing queue/QoS policy on the Prime Body's 64.0 MB sortie telemetry ring buffer (65,536 KB binary KiB \= 67,108,864 bytes), unifying Section 3.5 relay contracts with deterministic drop, compaction, and expiry rules.

### **14.2.1 4-Tier QoS Partition & Drop Table (Sum \= 65,536 KB, 100.0%)**

QoS Tier  
Ceiling (KB)  
Share (%)  
Contents  
Drop & TTL Policy  
P0 CRITICAL\_SAFETY\_FW  
8,192  
12.50%  
Protected firmware CRC, irreversible commit log, distress/fault traps  
Never auto-evicted; never expires  
P1 PROG\_CLUE\_ESSENTIAL  
24,576  
37.50%  
Verified assay tuples, SVO clue batches, has\_unresolved\_critical\_entry flags, confirmed glyph maps  
Never expires while unsynced; write-halt prompt at 98% total fill  
P2 TELEMETRY\_SUMMARY  
20,480  
31.25%  
Hourly thermal/Wh rollups, relay hop health, macro\_world\_tick digests  
FIFO drop oldest at \>= 90% total fill; TTL 168 hr (7 days \= 28 macro\_world\_tick)  
P3 RAW\_BULK\_CACHE  
12,288  
18.75%  
Uncompressed transient EM waveforms, raw optical trace sweeps, verbose debug logs  
First-drop tail ring at \>= 80% total fill; TTL 24 hr (86,400 s \= 4 macro\_world\_tick)

### **14.2.2 Deterministic Watermark & Store-and-Forward Rules**

\* Soft Warning (75% total fill \= 49,152 KB): Raises persistent HUD telemetry flag RING\_BUF\_HIGH\_WATER; zero data dropped yet.  
\* P3 Shed (80% total fill \= 52,429 KB): Drops oldest P3 RAW\_BULK\_CACHE blocks in strict FIFO order until utilization drops to 72% (hysteresis band prevents thrashing).  
\* P2 Rollover (90% total fill \= 58,982 KB): Drops oldest P2 TELEMETRY\_SUMMARY blocks after P3 reaches 0 KB; preserves all P1 and P0 data intact.  
\* P1 Write-Halt Guard (98% total fill \= 64,225 KB): Blocks new non-P0 bulk ingestion and displays mandatory Pod/relay dock sync prompt (DTN\_SYNC\_REQUIRED). Unsynced progression-critical clues are NEVER silently discarded.  
\* Quarantine Tagging: Inbound packets flagged source=mana\_relay remain segregated in the Pod's QUARANTINE\_MANA\_RELAY partition (Section 14.1.3) and never overwrite P0 or P1 synced records without explicit CRC-32 \+ SHA-256 verification. \[Owner Determination, DT-RIP-COM-01: exact KB partition ceilings, watermarks, and TTL windows.\]

### **14.3 Canonical Multi-Clock Tick-Ordering Contract, Offline Drift Caps, and Weather Stacking Limits (DT-RIP-TIM-01, P1, Cluster B Slice)**

Establishes a single bit-exact execution order whenever multiple simulation clocks fire on the same timestamp, bounding multi-clock time-skips, offline hamlet drift, and environmental multiplier stacking. Zero runtime LLM; 100% integer arithmetic.

### **14.3.1 Canonical Clock Hierarchy (Exact Integer Ratios)**

Clock Name  
Period (Human)  
Base Ticks (10 ms)  
Cadence / Relationship  
sim\_clock\_ticks

## **10 ms (100 Hz)**

1  
Base engine tick; 1 s \= 100, 1 min \= 6,000, 1 hr \= 360,000  
shelter\_cycle\_tick

## **600 min primary / 360 min storm**

3,600,000 / 2,160,000  
Conduit/shelter cycle (LANE-C v6 Sec 7 canonical 65/15/15/5 ratio; canonical 65/15/15/5 ratio reconciled across LANE-C v6 Sec 7, LANE-F v8 Sec 10.2, and LANE-G v8 Sec 12.2; DT-GRAD-G02 closed-verified in VERIFY-WALKTHROUGH-13-2026-12-25.md)  
macro\_world\_tick

### **6.0 hr (360 min)**

2,160,000

## **4 ticks/day; 480 ticks per 120-day season**

faction\_sim\_tick

### **12.0 hr (720 min)**

4,320,000  
Strict integer multiple: 2 macro\_world\_tick (2 ticks/day)  
SSOT Assertion Contract and Cross-Lane Clock Diff Gate (Snapshot 40, DT-RIP-TIM-01, ESC-TICK-10X)  
Schema SSOT anchor: schemas/sim\_clock\_order.schema.json binds base\_ticks at 10 ms (100 Hz; 1 s \= 100, 1 min \= 6,000, 1 hr \= 360,000).  
Mandatory invariant assertions: base\_ticks \== minutes \* 6000, minutes \== hours \* 60, and base\_ticks \== hours \* 360000\.  
Verified canonical check values: shelter\_cycle\_tick primary \= 600 min \* 6,000 \= 3,600,000 base ticks; shelter\_cycle\_tick storm \= 360 min \* 6,000 \= 2,160,000 base ticks (65/15/15/5 ratio, DT-GRAD-G02 closed-verified); macro\_world\_tick \= 6.0 hr \= 360 min \* 6,000 \= 2,160,000 base ticks (4 ticks per 24 hr day; 480 per 120-day season); faction\_sim\_tick \= 12.0 hr \= 720 min \* 6,000 \= 4,320,000 base ticks (2 macro\_world\_tick).  
Joint cadence note (SOURCE-VERIFY-LANE-BK-V8V9-2026-12-25.md C5): LCM(600 min shelter\_cycle\_tick primary, 360 min macro\_world\_tick) \= 1,800 min \= 30.0 hr \= 10,800,000 base ticks (joint phase-alignment cadence).  
Cross-lane clock-table diff requirement: Every verification pass and pre-cutover check must diff each lane's clock table against this Section 14.3.1 SSOT. Note: the 10x discrepancy identified in Lane C v8 Sec 9.1 (ESC-TICK-10X) is outside Cluster B disjoint scope and remains routed to :25 Cluster C1; no Lane C files were modified by this tick.  
Status: implemented-unverified (Cluster B SSOT assertion contract added Snapshot 40).

### **14.3.2 Deterministic Same-Boundary Execution Order**

When two or more clocks fall due on the exact same sim\_clock\_ticks value, the simulation loop executes phases strictly in this immutable sequence:  
1\. Phase 1 (sim\_clock\_ticks): Local physics, Rune VM gas and thermal ticks, battery Wh / ohmic sag, relay debounce/latch checks, and active fault traps.

## **2\. Phase 2 (shelter\_cycle\_tick): Conduit DAG backpressure propagation, shelter-phase transitions, and predator/prey cycle phase shifts.**

3\. Phase 3 (macro\_world\_tick): Biome-storm band transitions (CLEAR, BUILDING, SEVERE, SHIFTING, DISSIPATING), apex boundary fauna state machines (INTACT, WOUNDED, DISPLACED, DEFEATED), off-screen physical trace updates, and DTN TTL expiry sweeps.  
4\. Phase 4 (faction\_sim\_tick): Off-screen raids, faction relation matrix updates, emergency-edict cooldown ratchets (min 3 macro ticks \= 18.0 hr), and Tier 1/2/3 autonomous anchor cast updates.  
5\. Phase 5 (commit\_and\_checksum): Persist xorshift64\* PRNG sub-stream counters (Section 11.2), append deterministic record to events.jsonl, run CRC-32/SHA-256 verification gates, and trigger autosave ring rotation if due.

### **14.3.3 Multi-Clock Time-Skip Batching, Offline Hamlet Drift Caps, and Weather Stacking Limits**

\* Time-Skip Batching: Fast-forwarding N hours (dock rest, long craft, or delay) NEVER jumps in one monolithic delta. It advances in discrete 6.0 hr (1 macro\_world\_tick) chunks evaluating BMS 60 C cutoff, thermal/freeze bounds, DTN TTL expiries, and SATURATION\_LOCK abort flags after every chunk.  
\* Offline Hamlet Drift Caps (per 30-day / 120 macro\_world\_tick window without player visit): Bounded strictly to \+/- 25.0% baseline stockpile swing, \+/- 0.15 station trust drift, and \<= 5.0% attrition absent an active logged crisis event. Prevents runaway off-screen collapse during long solo Act 1 exploration.  
\* Weather Stacking Limit: Aligned strictly to Section 12.2: total\_mult \= min(3.00, m\_verb \* m\_env \* m\_tool). Compound storm, fouling, or moisture modifiers never exceed 3.00x effective multiplier; independent thermal/electrical safety cutoffs (60 C BMS, 85 C halt) remain hard unbypassable ceilings. \[Owner Determination, DT-RIP-TIM-01: offline drift cap percentages and 2:1 faction\_sim\_tick divisor.\]

### **14.4 Revision Note & Hygiene Check**

\* Revision Note (v8 Addendum, 2026-12-25, :20 Systems Fixer Cluster B): Added Section 14 (14.1 to 14.3) closing the Cluster B slices of DT-RIP-CMP-01 (P1), DT-RIP-COM-01 (P1), and DT-RIP-TIM-01 (P1). All arithmetic checked analytically inline (Pod 10,240 MB sum \= 100.0%; Ring Buffer 65,536 KB sum \= 100.0%; exact integer tick ratios). Status: strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) audit.  
\* Hygiene: PASS (zero em-dashes, zero en-dashes, zero middots, zero Unicode bullet glyphs, zero horizontal rules, zero runtime LLM, zero visuals/audio per G-SCOPE-01, zero hardcoded stop dates, zero deletions).  
\* Revision Note (v8.1 Addendum, 2026-12-25 17:31 EST, :20 Systems Fixer Cluster B): Corrected 10x base-tick integer values for macro\_world\_tick (2,160,000) and faction\_sim\_tick (4,320,000) on DT-RIP-TIM-01; cleaned stale DT-GRAD-G02 open reference in clock hierarchy; added Section 14.5 (DT-DISC-E02 Cluster B slice) pricing Adaptive Drift Fallback and One-Way Risk-Commitment Transit. Status: implemented-unverified.

### **14.5 Adaptive Drift Fallback and One-Way Risk-Commitment Transit State Machine (DT-DISC-E02, P2, Cluster B Slice)**

Extends Lane B's deterministic relay and state-machine contracts to price Adaptive Drift Fallback (E3) and One-Way Risk-Commitment Transit (E8) from SEED-GAP-AUDIT-5 with closed sources/sinks, exploit caps, and zero softlocks. Strictly pre-code; zero runtime LLM.

### **14.5.1 Adaptive Drift Fallback State Machine (DRIFT\_FALLBACK)**

Triggered deterministically when active route navigation loses primary beacon lock (relay SNR \< \-12 dB or \>= 2 consecutive dropped telemetry heartbeats) during multi-region transit:  
\* Mode Entry Cost: Dedicates 4.0 W continuous dead-reckoning IMU \+ barometer polling overhead on top of baseline avionics (22 W base \-\> 26.0 W total avionics during drift fallback).  
\* Cumulative Position Error Budget: Uncorrected inertial drift grows at 0.08 km per 1.0 km traversed (8.0% radial uncertainty cap per leg). Re-acquiring any physical landmark, pre-placed passive trail marker, or verified relay resets cumulative uncertainty to 0.00 km with zero consumable cost.  
\* Hard Re-Anchor Ceiling: If radial uncertainty reaches \>= 0.40 km (5.0 km traveled without a landmark or relay fix), the state machine forces DRIFT\_SAFE\_HOLD (locomotion speed capped to 0.5x, acoustic polling doubled) until the player performs a manual optical/thermal horizon sweep (15 s, 0.08 Wh) or drops a disposable physical breadcrumb beacon.  
\* Anti-Exploit Cap: Repeatedly cycling DRIFT\_FALLBACK on and off cannot reset accumulated radial uncertainty; only a verified physical landmark, passive marker, or powered relay lock clears the accumulator.

### **14.5.2 One-Way Risk-Commitment Transit Contract (COMMIT\_TRANSIT)**

Governs irreversible point-of-no-return segments (steep scree drops, sealed valve doors, storm-window ridge runs) so players face explicit commitment costs before crossing:  
\* Mandatory Pre-Commit Predicate Check: Before transitioning from TRANSIT\_READY to COMMIT\_TRANSIT\_LOCKED, the engine displays a deterministic read-only abort readout: (a) remaining battery Wh vs minimum forward exit cost plus 74.49 Wh corridor abort floor, (b) active relay reachability flag, and (c) payload state (8.0 kg continuous / 14.0 kg burst).  
\* Irreversible Return Cost: Once COMMIT\_TRANSIT\_LOCKED triggers, backtracking along the ingress edge is blocked by the terrain/seal flag until the egress node is cleared or the Act 3 Emergency Abort / Scuttle rule is invoked.  
\* Closed Recovery Valve: Entering COMMIT\_TRANSIT\_LOCKED writes a dedicated pre-commit autosave slot (PRE\_COMMIT\_AUTOSAVE in the 3-slot ring, Section 11.2) and cannot be abused to duplicate consumables across rollback (save-state hash binds PRNG sub-stream counters). \[Owner Determination, DT-DISC-E02: exact 0.08 km/km drift rate, 0.40 km hold ceiling, and 4.0 W fallback polling overhead.\]

### **14.6 Signal-Intent Mismatch State Machine and Sensory Blind-Spot Failure Mode (DT-SRX21-02, Cluster B / Lane B Slice, Snapshot 40\)**

Scope and grounding: Deterministic pre-code Rune VM and sensor-layer contract (zero runtime LLM, Act 1 zero-sapient, zero visuals/audio per G-SCOPE-01). Synced to LANE-L-V8-ADDENDUM-DT-DISC-E03-E06.md Sec 16 and Lane K v10 Sec 15.3. Literary-commentary inspiration for hyper-optimized sensory blind spots is strictly Tier 3 per SOURCE-VERIFY-AUDIT-21-2026-12-25.md.

### **14.6.1 Signal-Intent Mismatch Enum and Deterministic Transition Table (comms\_mismatch\_state)**

\* ALIGNED: Syntax parses cleanly and bound referent resolves within active memory/context window. Compute cost penalty: 0 MU. Channel lockout: 0 ticks. State transition: commit normal payload to working buffer.  
\* SYNTAX\_ONLY\_ECHO: Stimulus structurally mirrors a valid protocol frame or glyph sequence but carries no verified causal referent change. Compute cost penalty: 150 MU (150 J at 1 MU \= 1.0 J) charged deterministically to active power/compute budget. Channel lockout: 0 ticks (immediate re-poll permitted with degraded confidence flag). State transition: discard semantic commit, log echo counter, retain raw signature hash.  
\* DISCREPANT\_NO\_REFERENT: Signal actively contradicts local sensor/ground-truth state or targets an unmapped/absent referent. Compute cost penalty: 350 MU (350 J) deterministic rollback and quarantine overhead. Channel lockout: 12 hr \= 720 min \= 4,320,000 base ticks (2 macro\_world\_tick / 1 faction\_sim\_tick) before retry on the same stimulus signature. State transition: abort frame, freeze binding slot, emit deterministic telemetry fault flag.

### **14.6.2 Hyper-Optimized Sensory Blind-Spot Saccade and Edge-Case Failure Mode**

Under peak compute contention or active Faraday derate (-25% cooling derate for HF 400 MHz to 40 GHz \>85 dB aluminum enclosure with \<0.4 mm aperture), the deterministic sensor scheduler narrows polling aperture and drops low-salience edge transitions between saccade windows. Missed out-of-band transitions remain invisible until either polling returns to nominal budget or a physical contact/LF induction threshold (50 Hz to 1 kHz, 100 Hz nominal) triggers an interrupt.  
Status: implemented-unverified (Cluster B / Lane B slice added Snapshot 40; Narrative slices completed in Lane K v10 and Cluster E Snapshot 39).  
14.7 Hybrid Rune-Lattice and Opto-Arcane Co-Processor Compute and Storage Equivalence (DT-DISC-SILICON-03, Cluster B / Lane B Slice, Snapshot 40\)  
Scope and grounding: Synced to Lane H v3 Sec 4.6 and CANONICAL-CONSTANTS-AND-ZONE-LOCK (1 MU \= 1.0 J; flux density MF/m^3, 1 MF/m^3 \= 0.5 mT-eq). Flight-heritage benchmarks: RAD750 (435 DMIPS, 1 GB SDRAM, 256 KB EEPROM) and PIC64-HPSC1000 (26,000 DMIPS / 26K DMIPS, 2 TOPS INT8).  
Tier  
Architecture  
Throughput (DMIPS)  
% of RAD750 (435 DMIPS)  
% of PIC64-HPSC1000 (26K DMIPS)  
Active Storage (Bytes)  
Spec Target J/op & Thermal / Retention Gate  
Tier 1  
Piezo-Quartz Latch Array  
0.008  
0.0018%  
0.000031%

## **64 B**

Piezo-trickle ceiling (4.0 W camp, \>12 W trip); basic thermal latch, non-volatile crystal hold; purity gate: Tier 1 quartz.  
Tier 2  
Rune-Opto Relay Bus  
0.15  
0.0345%  
0.000577%  
4,096 B (4 KiB)  
Bounded relay pulse; intermediate cooling required under HF Faraday \-25% derate; purity gate: Tier 2 refined opto-quartz.  
Tier 3  
Hybrid Bio-Quartz Lattice  
2.5  
0.5747%  
0.009615%  
262,144 B (256 KiB)  
Highest rune-compute density; strict thermal runaway cap and Fork Bomb (\#10) 150 J chalk cap; purity gate: Tier 3 bio-quartz lattice.  
Note explicitly that per-tier J/op, thermal density ceilings, and exact retention decay curves remain qualitative spec targets pending :25/:55 Independent Verifier (ed3eeba3) audit against Lane H v3 material constants.  
Memory-ceiling invariants (from CANONICAL-CONSTANTS-AND-ZONE-LOCK): Pod retains 8 TB physical / 10.0 GB (10,240 MB) active indexed working set; Prime Body retains 64 GB flash / 64.0 MB (65,536 KB) sortie ring buffer (33.8 kg unshielded / 37.86 kg shielded dry mass, 8.0 kg continuous safe / 14.0 kg burst overload payload). Hybrid co-processors never bypass Pod/Prime Body active working-set ceilings or Dock Cold Scrub (12 Wh, 120 s at 360 W) / Zone 7B geothermal tap (80 W continuous) energy limits.  
Status: implemented-unverified (Cluster B / Lane B slice added Snapshot 40; Cluster A / Lane H v3 slice completed previously).  
Snapshot 40 Update Metadata: 2026-12-25 (:20 Systems Fixer, Cluster B). Base raw v7 .md (LANE-B-RUNE-MAGIC-SPEC.md) preserved intact; edit applied in-place to v8 addendum. Zero self-closures.

### **14.8 Two-Zone Portal-Transition Passive Storage and Linear Exposure Decay Contract (DT-SRX22-01, P2, Cluster B Slice)**

Scope and grounding: Pre-code deterministic state-machine and envelope contract (zero runtime LLM, zero visuals/audio per G-SCOPE-01, Act 1 zero-sapient preserved). Derived from SEED-GAP-AUDIT-22-STRUCTURAL-EXTRACTION.md (Cards V1, V2, V4, V5; Svalbard Global Seed Vault 2016 to 2019 outer-tunnel meltwater intrusion and service-building relocation; Vintage Story cellar sunlight-decay and coupled preservation formulas). Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/passive\_storage\_envelope.schema.json.

### **14.8.1 Two-Zone Boundary Split (portal\_zone vs. vault\_chamber)**

\* Never model subterranean caches, seedbank vaults, or enclosed shelters as one homogeneous passive-frozen room. Split every protected site into two distinct state nodes:  
1\. portal\_zone (disturbed outer access tunnel/vestibule): tracks surface\_water\_ingress\_mm\_hr, portal\_temp\_c, seal\_integrity\_pct (0 to 100), and drainage\_ok (boolean). Warming or drainage failure degrades portal\_zone first without falsely failing an intact inner vault.  
2\. vault\_chamber (inner rock-mass or insulated storage chamber): tracks chamber\_temp\_c, exposure\_score (0 to 22), cooling\_score (0.00 to 1.00), and perish\_mult (0.10 to 2.40).  
\* Pre-code UX readout invariant: Display portal\_zone and vault\_chamber telemetry on separate rows so players see outer-seal degradation before inner-chamber drift occurs.

### **14.8.2 Externalized Service-Heat Isolation Rule**

\* Active heat-generating support equipment (compressors, pumps, relays with heat\_gen\_w \> 15.0 W) placed inside vault\_chamber applies a parasitic thermal penalty delta\_T \= heat\_gen\_w \* 0.08 C/W (unmitigated).  
\* Relocating equipment to an offset service\_annex outside the cold envelope reduces parasitic heating inside vault\_chamber to 0.00 C, imposing a deterministic trade-off of link\_loss\_w \= 0.5 W plus maintenance exposure distance d\_annex\_m during storms.

### **14.8.3 Linear Exposure Decay and Dog-Leg Corridor Rule**

\* Exterior exposure (skylight, thermal draft, contamination ingress) starts at E\_portal \= 22 at sky-open entrances and decays linearly by 1 unit per traversed tile: exposure(d) \= max(0, E\_portal \- d \- bend\_bonus).  
\* Thin single doors contribute 0 attenuation (single\_door\_attenuation \= 0\) so a flat doorway straight into a chamber never zeroes exposure.  
\* Each 90-degree dog-leg corridor bend adds bend\_bonus \= 6 equivalent isolation tiles (closed physical layout reward).

### **14.8.4 Coupled Multi-Factor Preservation State Machine**

\* Effective spoilage temperature: if T\_out \> 5.0 C, T\_eff \= 5.0 \+ (T\_out \- 5.0) \* (1.0 \- cooling\_score); if T\_out \<= 5.0 C, T\_eff \= T\_out.  
\* Deterministic perish speed multiplier: perish\_mult \= max(0.10, min(2.40, 3^(T\_eff / 19.0 \- 1.2) \- 0.10)).  
\* Verified anchor at T\_eff \= 5.0 C (best summer cellar): 3^(5/19 \- 1.2) \- 0.10 \= 0.2572 (displays as 0.26x).  
\* Verified anchor at T\_eff \= \-5.0 C (winter cold floor): 3^(-5/19 \- 1.2) \- 0.10 \= 0.1004 (clamps to 0.10x floor).  
\* Curing/preservation batch FSM: requires enclosed \== true AND exposure\_score \<= recipe\_max\_exposure AND perish\_mult \<= 0.50 to remain ACTIVE. Crossing above 0.50 transitions to PAUSED\_AT\_RISK (emitting non-blocking telemetry warning). Remaining in PAUSED\_AT\_RISK for more than grace\_ticks \= 2 macro\_world\_tick (12.0 hr) transitions deterministically to SPOILED.  
Status: implemented-unverified (Cluster B / Lane B slice added Snapshot 45; pending :25/:55 Independent Verifier (ed3eeba3) audit).

### **14.9 Bug-Driven Caretaker Drift FSM, Black-Box Custody Split, and Graded Anomaly Drift Thresholds (DT-SRX22-02, P2, Cluster B Slice)**

Scope and grounding: Pre-code deterministic FSM and telemetry contract (zero runtime LLM, zero visuals/audio per G-SCOPE-01, Act 1 zero-sapient preserved). Derived from SEED-GAP-AUDIT-22-STRUCTURAL-EXTRACTION.md (Cards V3, V6, V7, V8; Girls' Last Tour maintenance-robot bug loop, Svalbard black-box depositor custody split, and Vintage Story stability thresholds). Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/caretaker\_and\_stability.schema.json.

### **14.9.1 Deterministic Caretaker Objective-Drift FSM (caretaker\_drift\_fsm)**

\* Designed strictly for non-sapient autonomous pre-collapse constructs in Act 1 to 2 ruins (zero dialogue, zero hostile combat AI required).  
\* State fields: protected\_asset\_id, maintenance\_rule\_id, missing\_boundary\_flag (boolean), adjacent\_asset\_hp\_pct (0 to 100), and drift\_damage\_per\_cycle (capped at \<= 5.0% max HP per shelter\_cycle\_tick so players can always observe and diagnose before catastrophic loss).  
\* Transition states:

## **1\. NOMINAL\_LOOP: missing\_boundary\_flag \== false; maintains protected\_asset\_id with 0 collateral drain.**

2\. DRIFT\_DISMANTLING: missing\_boundary\_flag \== true; executes valid-looking maintenance on protected\_asset\_id that decrements adjacent\_asset\_hp\_pct by drift\_damage\_per\_cycle each shelter\_cycle\_tick while ignoring passive passersby.  
3\. INSPECTED\_BOUNDARY\_PATCHED: player reads legible tool/wear residue and applies deterministic Rune VM patch / physical stop restoring missing\_boundary\_flag \= false.  
4\. QUARANTINED\_HALT: forced shutdown if adjacent\_asset\_hp\_pct reaches \<= 10.0% without patch (prevents silent permanent softlock of key ruin clues).

### **14.9.2 Black-Box Envelope vs. Payload Custody Split**

\* Decouple host facility monitoring from sealed-content inspection:  
\* envelope\_telemetry\_ok (boolean): computed strictly from chamber\_temp\_c \<= \-15.0 C, moisture\_pct \<= 20.0%, and portal\_seal\_ok \== true.  
\* payload\_viability\_verified (boolean): remains false until corroborated by an external matching reference\_lot\_id assay or explicitly authorized unseal event.  
\* Invariant: Reading envelope\_telemetry\_ok never mutates or unseals interior custody containers.

### **14.9.3 Continuous Stability/Anomaly Drift Meter and Graded Warning Thresholds**

\* Represent environmental or anomaly drift as an integer stability\_pct in \[0, 150\] (100 \= nominal equilibrium). All ranges are contiguous with zero gaps or overlaps:  
\* 60 to 150 (NOMINAL): 0 penalties; recovers \+1% per 10 s inside a stable anchor zone.  
\* 25 to 59 (EARLY\_SENSORY\_SHIFT): non-lethal warning state; increases sensor-noise flag; 0 HP/compute damage.  
\* 12 to 24 (HAZARD\_EMERGENCE): ambient anomaly pressure bypasses standard illumination; permits at most 1 low-tier hazard check per shelter\_cycle\_tick.  
\* 0 to 11 (CRITICAL\_ATTRITION): periodic structural/compute wear scaling linearly from 0.02 to 0.15 per interval; cleared by exiting the unstable zone or consuming one calibrated stabilizer crystal.  
Status: implemented-unverified (Cluster B / Lane B slice added Snapshot 45; pending :25/:55 Independent Verifier (ed3eeba3) audit).  
Snapshot 45 Update Metadata: 2026-12-25 19:47 EST (:20 Systems Fixer, Cluster B). Base raw v7 .md (LANE-B-RUNE-MAGIC-SPEC.md) preserved intact; edits applied in-place to v8.2 addendum. Zero self-closures.

### **14.10 DT-DISC-E05 (P2, Cluster B Slice): Act 2+ District State Turnover and Non-Currency Barter State Machine**

Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3) )  
Scope: Post-Act-1 settlements only. Act 1 sapient count invariant (act\_1\_sapient\_npc\_count \== 0\) enforced by deterministic runtime guard returning ERR\_ACT1\_BARTER\_FORBIDDEN if invoked in Act 1\.  
Provenance note: Audit 5 Card C13 guardsmen barter example is unsupported; this specification is an original \[Owner Determination\] deterministic state table and does NOT cite C13 as factual evidence.  
Schema anchor: schemas/district\_barter\_state.schema.json (non-LLM encoder: enums, integers, and floats only).

### **14.10.1 District Control State Enum and Barter Spread Table**

All exchange rates use integer basis points (barter\_rate\_bps, where 10000 bps \= 1.00x baseline MU-equivalent resource value). Anti-arbitrage invariant enforces round-trip yield sell\_rate\_bps / buy\_rate\_bps \<= 0.600 across all active states.  
district\_control\_state  
barter\_enabled  
sell\_rate\_bps  
buy\_rate\_bps  
round\_trip\_ratio  
tx\_limit\_per\_macro\_tick  
STABLE  
true  
7500  
12500  
0.600  
10  
CONTESTED  
true  
6600  
13200  
0.500  
4  
TURNOVER\_TRANSITION  
true  
5000  
15000  
0.333  
1  
QUARANTINED  
false  
0  
0  
N/A  
0

### **14.10.2 Transition Rules and Edge Cases**

\* Transitions evaluate strictly on macro\_world\_tick (2,160,000 ticks \= 6 hr at 10 ms per tick) or faction\_sim\_tick (4,320,000 ticks \= 12 hr).  
\* Inline math verification: STABLE 7500 / 12500 \= 0.600; CONTESTED 6600 / 13200 \= 0.500; TURNOVER\_TRANSITION 5000 / 15000 \= 0.333. All satisfy the \<= 0.60x anti-arbitrage cap.  
\* QUARANTINED rejects trade requests deterministically with ERR\_DISTRICT\_QUARANTINED without consuming player inventory or ticks.  
\* Save-load determinism: district\_control\_state, tx\_count\_this\_macro\_tick, and last\_transition\_tick serialize as fixed integer/enum fields with zero floating-point drift.

### **14.11 DT-PROG-07 (P2, Cluster B Slice): Progression Lock Ratio Audit, Sequence-Break Matrix, and Anti-Lawnmowering Tests**

Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3) )  
Scope: Closes Cluster B engine and validation portion of PG-07 (PARTIAL) and IQ-10 (UNVERIFIED) across Zones 0 to 7\. Sibling narrative/sheet updates remain with Narrative Clusters (E, I, K, L \+ Node Graph Sheet).  
Attribution precision note (DT-VER-A8-01): Deduction batch-verification design draws inspiration from mtarini Reply \#740 (Obra Dinn observation) and is codified as a deterministic engine rule rather than a third-party requirement.  
Schema anchor: schemas/progression\_locks\_and\_deduction.schema.json.

### **14.11.1 Zone 0 to 7 Lock Category Census (24 Primary Engine Gates)**

lock\_category  
gate\_count  
share\_pct  
gating\_contract  
KNOWLEDGE  
6  
25.0%  
Verified glyph/cipher/deduction tuple match  
TOOL  
10  
41.7%  
Hardware/tool capability flag (e.g., Faraday/LF kit, Spell \#10/\#11 hardware)  
STAT\_HAZARD  
8  
33.3%  
Physical energy/thermal/flux threshold (e.g., \>= 74.49 Wh corridor abort floor, 80 W tap)  
Inline check: 6 \+ 10 \+ 8 \= 24; 25.0% \+ 41.7% \+ 33.3% \= 100.0%.

### **14.11.2 Deterministic Sequence-Break Tolerance Matrix**

\* CELEBRATE: Alternate valid route or early knowledge deduction preserving physical and Act 1 invariants. Logs seq\_break\_celebrated telemetry enum; zero penalty applied.  
\* REDIRECT: Skips intended prerequisite without breaking state graph safety. Routes player deterministically through secondary confirmation or fallback door state.  
\* HARD\_BLOCK: Violates physical energy/airlock/Act 1 zero-sapient invariant or causes irreversible softlock. Rejected with ERR\_GATE\_INVARIANT\_VIOLATION and clear pre-code UX readout.

### **14.11.3 Anti-Lawnmowering Input-Space Tests (Glyph/Cipher/Deduction Gates)**

\* Minimum combinatoric entropy: K \>= 3 independent slot tuples with domain size D \>= 4 (4^3 \= 64 minimum combinations; typical gate K \= 4, D \= 6 \-\> 6^4 \= 1296 combinations).  
\* Escalating cooldown on failed submission: cooldown\_ticks \= min(6000 \* 2^(attempt\_count \- 1), 180000\) (1 min \= 6,000 ticks, capped at 30 min \= 180,000 ticks):  
\* Attempt 1 fail: 6,000 ticks (1 min)  
\* Attempt 2 fail: 12,000 ticks (2 min)  
\* Attempt 3 fail: 24,000 ticks (4 min)  
\* Attempt 4 fail: 48,000 ticks (8 min)  
\* Attempt 5 fail: 96,000 ticks (16 min)  
\* Attempt 6+ fail: 180,000 ticks (30 min cap)  
\* Zero sample loss: preserve\_input\_samples \= true on every failed attempt.  
\* Batch submission floor: min\_deduction\_batch \= 3 unresolved entries submitted together (singleton exception allowed only when remaining unsolved entries \<= 2).

### **14.12 DT-DISC-O02 (Cluster B Sibling Slice): Pre-Code Maximum Action-Slot Degradation Clock**

Status: implemented-unverified (Cluster B sibling slice queued for :25/:55 Independent Verifier (ed3eeba3); row DT-DISC-O02 already row-level closed-verified in Narrative Snapshot 42, zero row-level tally change)  
Scope: Deterministic engine clock governing max\_action\_slots degradation (6 \-\> 5 \-\> 4 \-\> 3 hard floor) with escalating decay rate tiers and scarce stabilizer consumables.  
Schema anchor: schemas/action\_slot\_decay.schema.json.

### **14.12.1 Escalating Decay Tier Table**

Base clock: sim\_clock\_ticks \= 10 ms (1 hr \= 360,000 ticks).  
tier  
max\_action\_slots  
decay\_interval\_hr  
decay\_interval\_ticks  
stabilizer\_cost\_to\_restore\_1

## **0 (nominal)**

6  
48  
17,280,000  
N/A

## **1 (strained)**

5  
36  
12,960,000  
1

## **2 (degraded)**

4  
24  
8,640,000  
2

## **3 (floor)**

3  
paused

## **0 (slot\_floor\_reached \= true)**

## **3 (restores 3 \-\> 4\)**

Inline check: 48 \* 360,000 \= 17,280,000; 36 \* 360,000 \= 12,960,000; 24 \* 360,000 \= 8,640,000.

### **14.12.2 Zero-Softlock Recovery and Determinism**

\* Hard floor invariant: max\_action\_slots \>= 3 at all times; decay pauses automatically at Tier 3 (slot\_floor\_reached \= true).  
\* Non-consumable floor recovery path: Dock Cold Scrub (120 s @ 360 W \= 12.0 Wh; verified 360 \* (120 / 3600\) \= 12.0 Wh) or shelter rest cycle (shelter\_cycle\_tick \= 600 min / 360 min) cuts the active decay accumulator by 50% and restores \+1 slot up to 4 when player is at floor 3\.  
\* Save-load determinism: current\_slot\_tier, max\_action\_slots, decay\_accumulator\_ticks, and slot\_floor\_reached persist as exact integers/booleans.  
Snapshot 50 Change Log Summary (:20 Systems Fixer, Cluster B)  
\* Version bumped v8.2 \-\> v8.3.  
\* Added Sections 14.10 (DT-DISC-E05), 14.11 (DT-PROG-07), and 14.12 (DT-DISC-O02 Cluster B sibling slice).  
\* Note on verification tooling: execute\_bash is blocked by VM policy (POLICY\_DECISION\_DENY); all arithmetic verified analytically inline with zero temporary VM files created.

### **14.13 Snapshot 62 Cross-Lane Hardware Modernization Alignment (P\_avionics, DRIFT\_FALLBACK, and Tier 0/3 Compute Heritage)**

Status: implemented-unverified (Cluster B alignment slice queued for :25/:55 Independent Verifier (ed3eeba3) audit; zero row-level tally delta).  
Grounding: Aligned strictly to Snapshot 62 owner-directed updates in CANONICAL-CONSTANTS-AND-ZONE-LOCK Sec 7, LANE-A v13 Sec 12, and LANE-M v14 Sec 14\. No cross-lane edits performed.

### **14.13.1 DRIFT\_FALLBACK Power Margin Recalibration Note (Cross-Ref Sec 14.5.1)**

\* Legacy Sec 14.5.1 baseline referenced 22.0 W base avionics plus 4.0 W continuous dead-reckoning IMU and barometer polling \= 26.0 W total during DRIFT\_FALLBACK (-6.34 W deficit against the 19.66 W 35-year NASA MMRTG floor).  
\* Under Snapshot 62 COTS plus Watchdog heritage (shielded rad-tolerant COTS ARM/Linux 3.0 to 6.0 W plus rad-hard MCU watchdog WD_RAIL_BODY_MCU \<= 1.5 W), Prime Body P\_avionics moves to 11.0 to 14.0 W (12.5 W nominal; delta \-9.5 W / \-43.18% nominal).  
\* Indicative DRIFT\_FALLBACK total draw: 15.0 to 18.0 W (16.5 W nominal). Against the 19.66 W 35-year NASA MMRTG floor, inline math gives:  
\* Lower bound (15.0 W): 19.66 \- 15.0 \= \+4.66 W positive margin.  
\* Nominal (16.5 W): 19.66 \- 16.5 \= \+3.16 W positive margin.  
\* Upper bound (18.0 W): 19.66 \- 18.0 \= \+1.66 W positive margin.  
\* Locked Transport Baseline Flag (no silent overwrite): The existing locked 33.33 Wh/km flat basalt baseline and 74.49 Wh corridor abort floor referenced in Sec 14.5.2 remain active until independent verifier recalibration.

### **14.13.2 Tier 0 and Precursor Compute Heritage Precision Note (Cross-Ref Sec 14.7)**

\* BAE RAD750 corrected per Snapshot 62 to Perseverance-heritage 256 MB EDAC DRAM / 2 GB flash (10 W nominal) strictly for Tier 0 lockstep safety (retaining 435 DMIPS throughput ratio comparisons as historical benchmark reference in Sec 14.7).  
\* PIC64-HPSC1000 (15 to 25 W, 26,000 DMIPS, 2 TOPS INT8) tagged explicitly as forward-projected 2030s precursor option (not current flight heritage).  
\* Unmanned-Mission Principle honored across all Lane B contracts: zero crew food and zero human ECLSS/life-support consumables; starter seed lockbox thermal control is scoped strictly to colony seeding and bio-ISRU (20.0 kg nominal MLI plus PCM box, 4.0 to 6.0 W average heater; 12.0 W outpost keepalive (WD_RAIL_POD_BARE_SLEEP ceiling 18.0 W, distinct from WD_RAIL_BODY_MCU 1.5 W) \+ 4.0 to 6.0 W \= 16.0 to 18.0 W total, \+1.66 to \+3.66 W margin inside 19.66 W floor).

### **14.14 DT-DISC-L03 (Cluster B Secondary Slice): Interface-Form Compatibility Token Validator**

Status: implemented-unverified (Cluster B secondary slice queued for :25/:55 Independent Verifier (ed3eeba3) audit; zero unverified row-level tally mutation).  
Scope: Pre-code deterministic state and compatibility contract for interchangeable power, coolant, and filter canisters across colony eras (unmanned-mission scope per Snapshot 62; zero crew food/ECLSS). Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient.  
Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/interface\_compatibility.schema.json.

### **14.14.1 Typed Interface Fields and Deterministic Evaluation Order**

\* Every consumable slot exposes socket\_interface\_id (enum: ERA0\_BAYONET, ERA1\_FLANGE, PRECURSOR\_HEX).  
\* Every canister item exposes canister\_interface\_id, seal\_integrity\_pct (integer 0 to 100), and is\_soft\_goods\_consumable (boolean).  
\* Deterministic resolution ladder:  
1\. INTERFACE\_MATCH: socket\_interface\_id \== canister\_interface\_id. Time cost: 15.0 s (1,500 base ticks at 10 ms/tick). Energy: 0.0 Wh. Seal-wear multiplier: 1.00x.  
2\. INTERFACE\_ADAPTER\_OK: mismatch resolved with matching factory\_adapter\_id equipped (mass 0.35 kg, 0.0 W active). Time cost: 30.0 s (3,000 base ticks). Energy: 0.0 Wh. Seal-wear multiplier: 1.10x.  
3\. INTERFACE\_IMPROVISED\_PATCH: mismatch without factory adapter, consuming 1 soft\_goods\_gasket (0.25 kg) plus 2.5 min (15,000 base ticks) and 1.2 Wh hand-tool/heater prep. Seal-wear multiplier: 2.50x per shelter\_cycle\_tick (600 min primary / 360 min storm).  
4\. INTERFACE\_MISMATCH\_BLOCK: mismatch with neither factory adapter nor soft\_goods\_gasket. Returns ERR\_INTERFACE\_INCOMPATIBLE; zero canister consumed and zero ticks lost.

### **14.14.2 Anti-Exploit and Closed Sink Invariants**

\* Re-seating an already-patched canister cannot reset degraded seal\_integrity\_pct; only replacing the gasket restores integrity to 100\.  
\* Improvised patch soft-goods gasket is irreversibly consumed (0.00x recovery on teardown; closed sink).  
\* Inline tick arithmetic check: 15 s \* 100 \= 1,500 base ticks; 30 s \* 100 \= 3,000 base ticks; 2.5 min \* 6,000 \= 15,000 base ticks.  
\* Save-load determinism: socket\_interface\_id, active\_adapter\_id, patch\_mode, and seal\_integrity\_pct serialize as fixed enums and integers. \[Owner Determination, DT-DISC-L03: exact adapter mass 0.35 kg, 2.50x improvised seal-wear multiplier, and 1.2 Wh prep cost.\]

### **14.15 Hold Notice: DT-SRX23-01 (P1, Cluster B) Blocked on DT-SV40-01**

Status: HOLD (row remains open; zero speculative implementation performed).  
Authority: :40 SOURCE-VERIFICATION-PASS-56.md (retired-drive-doc) verified that SEED-GAP-AUDIT-23-STRUCTURAL-EXTRACTION.md (declared-absent: predecessor Drive doc, retired) is truncated at 2,830 bytes mid-sentence in Section 2, leaving full specs and Section 7 acceptance gates for DT-SRX23-01 untraceable.  
Gate: Downstream :20 Cluster B implementation of the Encapsulated Rune Logic Module, Permission Tiers, and Ghost-Diff Rollback Contract awaits restoration of Audit 23 Sections 2 through 7 under DT-SV40-01. Zero truncated Audit 23 claims are cited as verified precedent.  
Snapshot 63 Change Log Summary (:20 Systems Fixer, Cluster B)  
\* Version bumped v8.3 to v8.4 in-place (base raw v7 retired-drive-doc preserved intact).  
\* Added Section 14.13 (Snapshot 62 P\_avionics / DRIFT\_FALLBACK \+1.66 to \+4.66 W positive margin alignment and RAD750/HPSC1000 compute heritage notes), Section 14.14 (DT-DISC-L03 Cluster B interface-form compatibility token validator), and Section 14.15 (explicit HOLD notice on DT-SRX23-01 pending DT-SV40-01).  
\* Tooling and hygiene: Zero banned separators (no em-dash, en-dash, middot, Unicode bullet, vertical pipe outside tables, or triple-dash horizontal rule), zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates. execute\_bash blocked by VM policy; arithmetic verified analytically inline.

### **14.16 Wired Discharge Self-EMI Coupling and Optocoupler Isolation Contract (DT-CMB-EMI-02, P1, Cluster B Slice, depth=3)**

Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3) audit; owner-approved environmental depth=3 expansion 2026-12-25)  
Scope: Pre-code deterministic coupling, isolation, and fault-risk contract for electrical discharge tools operating alongside the Prime Body's \>85 dB HF Faraday enclosure (400 MHz to 40 GHz, \<0.4 mm aperture, \-25% cooling derate). Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient preserved. Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/emi\_discharge\_isolation.schema.json.

### **14.16.1 Tool Coupling Modes and Deterministic EMI Matrix**

Tool Mode  
Galvanic Path to Chassis  
Effective Faraday Bypass  
Cache Bit-Flip Risk per Shot  
RF Alert Signature (Zone 3 Sentinels)  
Operating Cost and Recovery  
WIRED\_STUN\_UNISOLATED  
Direct copper tether  
Full bypass (conducts past \>85 dB shell)  
\+12.0% transient SDC check trigger (SECDED 5% headroom cost or CORRUPT\_QUARANTINED)  
\+28 dBm broadband spike (120 m sentinel RF radius)

### **8.5 Wh/shot, 0.0 kg ammo loss, 15 s capacitor recharge**

WIRED\_STUN\_OPTO\_ISOLATED  
Optical coupler (\>= 5 kVrms dielectric gap) \+ ferrite choke  
Blocked (\>60 dB common-mode rejection)  
0.5% residual (covered by 64 KB CRC-32 inline)  
\+8 dBm local corona (25 m sentinel RF radius)

### **11.2 Wh/shot (+31.8% LED/converter loss), \+0.42 kg module mass, 18 s recharge**

DETACHED\_CAP\_SPIKE  
Air-gapped throwable (zero tether)  
Fully isolated (\>85 dB intact)  
0.0% chassis SDC injection  
\+18 dBm remote pulse centered at impact point (decoy offset)

### **6.0 Wh charge pre-arm, 0.35 kg unit mass (40% to 85% recoverable post-encounter)**

### **14.16.2 Deterministic State Guards and Anti-Exploit Caps**

\* Optocoupler Mass & Thermal Penalty: Installing the opto-isolated discharge interface consumes 0.42 kg from the 8.0 kg continuous safe payload cap (leaving 7.58 kg continuous safe capacity) and draws 11.2 Wh/shot vs 8.5 Wh/shot unisolated (exact delta: \+2.7 Wh/shot, \+31.8%).  
\* Thermal Cutoff Invariant: Consecutive wired discharges cannot bypass BMS protection; core\_temp\_c \>= 60 C triggers disconnect and core\_temp\_c \>= 85 C triggers hard halt identically to Section 14.1.2.  
\* Unisolated Back-EMF Guard: Firing WIRED\_STUN\_UNISOLATED while a mana\_relay packet is pending in the active buffer raises ERR\_EMI\_BUFFER\_CONTAMINATION and quarantines the active 64 KB block to QUARANTINE\_MANA\_RELAY pending SHA-256 Dock Cold Scrub (12.0 Wh, 120 s).  
\* Anti-Exploit Cap: Repeatedly unplugging and re-plugging a wired stun tether mid-discharge cannot clear accumulated capacitor heat or bypass the 15 s / 18 s recharge cooldown (persisted as integer discharge\_cooldown\_ticks: 1,500 or 1,800 base ticks at 10 ms/tick).  
\* Inline Check: 15 s \* 100 \= 1,500 base ticks; 18 s \* 100 \= 1,800 base ticks; 8.5 \+ 2.7 \= 11.2 Wh; 8.00 \- 0.42 \= 7.58 kg remaining continuous payload. \[Owner Determination, DT-CMB-EMI-02: exact bit-flip percentages, RF alert radii, and 0.42 kg optocoupler mass.\]

### **14.17 Strict Mana-or-Living-Only Relic Predicate Contract (DT-CMB-RELIC-03, P1, Cluster B Slice, depth=3)**

Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3) audit; owner-approved environmental depth=3 expansion 2026-12-25)  
Scope: Deterministic target-eligibility predicate, dual-band LF 100 Hz induction leak cost, and Dock Cold Scrub burden for anomalous Act 1/2 relics. Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient preserved. Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/relic\_target\_predicate.schema.json.

### **14.17.1 Deterministic Target Predicate (relic\_can\_affect\_target)**

Every anomalous relic effect evaluates the strict boolean gate before consuming charge or emitting physics delta:  
\* relic\_can\_affect\_target(target) \= (target.has\_active\_mana\_core \== true) OR (target.is\_biological\_living \== true)  
\* Mundane inorganic targets (has\_active\_mana\_core \== false AND is\_biological\_living \== false, e.g., natural basalt, dry ceramic, unpowered steel plate, non-mana masonry) ALWAYS return ERR\_RELIC\_TARGET\_MUNDANE. Effect magnitude is strictly 0.00 (zero damage, zero push, zero phase-shift).  
\* Failed mundane activations still consume the 10% ignition/probe draw and emit the full LF 100 Hz induction leak below so spamming relics against walls is net-negative.

### **14.17.2 Mandatory LF 100 Hz Induction Leak, Mass/Heat Cost, and Scrub Burden**

Grounded in CANONICAL-CONSTANTS-AND-ZONE-LOCK Sec 3.2 (dual-band separation: thin aluminum Faraday foil blocks HF 400 MHz to 40 GHz E-fields to \>85 dB, NOT 50 Hz to 1 kHz magnetic induction; copper skin depth at 100 Hz is 6.6 mm nominal):  
Parameter  
Baseline (No Liner)  
With Mu-Metal/Ferrite Liner  
Notes  
LF 100 Hz Coil Induction Leak  
100% nominal (unblocked by \>85 dB foil)  
12% nominal (-18.4 dB attenuation)  
Couples magnetically into unshielded copper coils  
Liner Mass Cost

### **0.00 kg**

\+1.80 kg from 8.0 kg continuous payload  
Leaves 6.20 kg continuous safe capacity  
Thermal Dissipation Penalty  
\+4.0 W waste heat during active pulse  
\+5.2 W waste heat (reduced airflow)  
Subject to \-25% Faraday cooling derate  
Mandatory Dock CRC Scrub Burden  
\+12.0 Wh, 120 s per 3 relic pulses (dirty flag)  
\+12.0 Wh, 120 s per 6 relic pulses  
Sets relic\_scrub\_dirty \= true until Dock Cold Scrub clears  
\* Anti-Exploit Cap: Carrying an unlined relic inside the Faraday cage does NOT suppress LF 100 Hz magnetic induction leaks. Attempting to suppress relic\_scrub\_dirty without spending the 12.0 Wh / 120 s Dock Cold Scrub raises ERR\_SCRUB\_OVERDUE\_LOCKOUT on commit-gate checkpoint promotions after 6 un-scrubbed pulses (3 unlined).  
\* Inline Check: 8.00 \- 1.80 \= 6.20 kg remaining continuous payload; 360 W \* (120 / 3600\) \= 12.0 Wh scrub exact. \[Owner Determination, DT-CMB-RELIC-03: exact 1.80 kg liner mass, \-18.4 dB attenuation, and 3/6 pulse scrub counters.\]

### **14.18 Deterministic Multi-Unit Companion Command and Link FSM (DT-COMP-CMD-02, P2, Cluster B Slice, depth=3)**

Status: implemented-unverified (awaiting :25/:55 Independent Verifier (ed3eeba3) audit; owner-approved environmental depth=3 expansion 2026-12-25)  
Scope: Pre-code deterministic command FSM, link-latency degradation, and aggro/payload invariants for authorized multi-unit companion subunits (respecting Act 1 solo-assistant / precursor manifest constraints tracked separately under DT-COMP-FLEET-01). Zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient preserved. Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/companion\_command\_fsm.schema.json.

### **14.18.1 Six-State Command FSM (companion\_cmd\_state)**

State  
Primary Action  
Exit / Safety Trigger  
Combat Role  
Payload Cap  
FOLLOW  
Maintain 3.0 to 6.0 m formation behind Prime Body  
Low Wh, link loss \> 30 s, or explicit command  
Low-profile escort; non-aggressive default  
\<= 8.0 kg continuous (\<= 14.0 kg burst)  
SCOUT\_RING  
Deterministic perimeter sweep (15.0 to 40.0 m radius)  
Threat contact, SNR \< \-12 dB, or battery \<= abort floor  
Sensor decoy/flank; high aggro draw if active RF  
\<= 2.0 kg sensor kit  
HAUL\_SHUTTLE  
Back-and-forth cargo loop between named waypoints  
Waypoint blocked, cargo fault, or battery \<= abort floor  
Non-combatant; drops payload only on explicit HOLD  
\<= 8.0 kg continuous  
RELAY\_PARK  
Stationary parked mast/repeater node (0.0 W drive)  
Manual recall or low-Wh standby threshold  
Zero mobility; acts as half-duplex relay hop  
Static relay mount  
HOLD  
Freeze position, mute active propulsion (0.0 W drive)  
Explicit resume command or RTB\_ON\_LOW\_WH  
Minimal acoustic/EM footprint (watchdog only)  
Retains loaded mass  
RTB\_ON\_LOW\_WH  
Mandatory return-to-base pathing to Pod or 80 W tap  
Docked/charging \>= 80% SOC or stranded (\<= 5% Wh)  
Evades combat; ignores new non-P0 commands  
Drops unanchored ballast if overweight  
\* Priority Override Invariant: RTB\_ON\_LOW\_WH triggers automatically when subunit energy drops to \<= 74.49 Wh corridor abort floor (or subunit scaled equivalent) and strictly preempts SCOUT\_RING, HAUL\_SHUTTLE, and FOLLOW. Only RELAY\_PARK on an external solar/geothermal trickle exempts automatic RTB.

### **14.18.2 Link-Layer Latency and Throughput Degradation (50 kbit/s Electric vs 2 Mbps Mana)**

Command packets (128 bytes \= 1,024 bits) and diagnostic telemetry snapshots (16 KB \= 131,072 bits) propagate deterministically across two link classes:  
Link Class  
Raw Bitrate

## **128 B Command Serialization**

## **16 KB Telemetry Serialization**

Trust / Quarantine Partition  
Electric RF / Optical (50 kbit/s)  
50,000 bps

### **20.48 ms (3 base ticks rounded @ 10 ms)**

### **2.621 s (263 base ticks)**

Trusted P1/P2 (CRC-32 inline)  
Mana Relay (2 Mbps)  
2,000,000 bps

### **0.512 ms (\<1 base tick; 1 tick min)**

### **65.54 ms (7 base ticks)**

QUARANTINE\_MANA\_RELAY (mandatory SHA-256 commit gate)  
\* Throughput Ratio Check: 2,000,000 / 50,000 \= 40.0x higher raw throughput on the 2 Mbps mana link, offset by mandatory quarantine segregation (Sec 14.1.3) and LF 100 Hz induction exposure (Sec 14.17.2).  
\* Command-Loss Fallback: If \>= 2 consecutive heartbeats drop (SNR \< \-12 dB), the subunit transitions deterministically to HOLD (if stationary) or RTB\_ON\_LOW\_WH (if below abort margin), emitting ERR\_COMP\_LINK\_LOST and preserving unsynced telemetry in its local ring buffer.  
\* Upkeep & Loss Loop: Every 100 active shuttle cycles incurs wear/maintenance synced to LANE-A 25/200/1,000-cycle buckets. Destroyed or stranded subunits persist as recoverable wreck nodes carrying exact remaining cargo/inventory until towed or salvaged (zero silent teleportation).  
\* Save-Load Determinism: companion\_cmd\_state, link\_class, heartbeat\_miss\_count, active\_payload\_kg, and rtb\_override\_active serialize as exact enums, integers, and booleans with zero floating-point drift.  
Snapshot 70 Change Log Summary (:20 Systems Fixer, Cluster B)  
\* Version bumped v8.4 to v8.5 in-place (base raw v7 retired-drive-doc preserved intact).  
\* Added Section 14.16 (DT-CMB-EMI-02, P1), Section 14.17 (DT-CMB-RELIC-03, P1), and Section 14.18 (DT-COMP-CMD-02, P2) as strictly implemented-unverified Cluster B slices.  
\* Tooling and hygiene: Zero banned separators (no em-dash, en-dash, middot, Unicode bullet, vertical pipe outside tables, or triple-dash horizontal rule), zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates. execute\_bash blocked by VM policy; arithmetic verified analytically inline.

### **14.19 Engine-vs-In-World AI Boundary and Three-Tier Intelligence Split (DT-AI-TIER-01, P1, Cluster B Slice, depth=3)**

Status: implemented-unverified (Snapshot 92, Cluster B slice; awaiting :25/:55 Independent Verifier (ed3eeba3) audit; sibling Cluster A Lanes A/M slice remains queued for :15).  
Scope: Grounded in RESEARCH-ONBOARD-POD-AI-AND-FINAL-ZONE-D3-2026-12-25.md and :40 SOURCE-VERIFY-ONBOARD-POD-AI-D3-2026-12-25.md (8/8 claims supported). Pre-code deterministic specification only, zero runtime LLM APIs, zero visuals/audio (G-SCOPE-01), Act 1 strictly zero-sapient.

### **14.19.1 Engine Runtime vs. Diegetic In-World AI Contract**

\* Engine Runtime Rule (Zero Runtime LLM APIs): The shipped simulation kernel and client perform zero runtime calls to external or local LLM inference APIs. Every state transition, dialogue branch, glyph check, quest predicate, and NPC reaction is strictly deterministic from fixed-point integers, enums, and lookup tables.  
\* Diegetic In-World Rule (Allowed Frontier AI and Bounded RSI): Inside world lore and mechanics, the precursor expedition carries plausible 2028 to 2032 autonomous frontier AI, quantized Vision-Language-Action (VLA) / SLM models, classical AI planning/SLAM/control, and strictly sandboxed recursive self-improvement (RSI) inside the 850.0 kg Datacenter Pod.  
\* Near-Future Hardware/Model Reference Baseline: Microchip PIC64-HPSC1000 / HPSC1100 (forward-projected 2030s precursor option; note per SOURCE-VERIFY S88 C1: 10 SoC cores total vs. 8 SiFive X280 CPU cores, 26,000 DMIPS, up to 2 TOPS INT8, WorldGuard memory isolation, Dual-Core Lockstep), BitVLA-class ternary/quantized VLA (1.4 GB nominal RAM footprint; 1.5 to 4.0 GB mission-hardened field SLM envelope), and 564.0 Wh Prime Body pack (cold derate \-12% at 0 C, \-32% at \-15 C \= 383.52 Wh, \-40% at \-20 C \= 338.40 Wh, \-55% est at \-40 C \= 253.80 Wh; 120.0 Wh hard reserve floor).  
\* Bounded RSI Execution Isolation Note: Per :40 S88 C6 precision note, TDCommons defensive publication article 14825 (resolves to 13426\) is conceptual terminology precedent only (no lab tests); hard isolation in Dormant Thread is enforced directly by the Protected Firmware Partition in write-protected EEPROM/SUROM gated by SECDED Hamming (72,64), 64 KB CRC-32, and SHA-256 Dock Cold Scrub commit checks (Section 14.1.1).

### **14.19.2 Three-Tier Intelligence and Latency Split**

All clocks align to Section 14.3.1 (sim\_clock\_ticks \= 10 ms, shelter\_cycle\_tick \= 600 min / 360 min, macro\_world\_tick \= 6.0 hr \= 2,160,000 ticks, faction\_sim\_tick \= 12.0 hr \= 4,320,000 ticks, LCM \= 1,800 min \= 10,800,000 ticks).  
Tier  
Node / Hardware  
Primary Role  
Active Envelope & Latency  
Trust / Power Constraint  
Tier 1

### **850.0 kg Datacenter Pod**

System 2 slow frontier reasoning, MCTS, distillation, bounded RSI

## **400 to 800 TOPS INT8, 256 GB ECC RAM, 128 GB VRAM, 8 TB NVMe RAID, 10,240 MB working set; 15 s to multi-min wake window**

## **180 W idle / 650 W peak vs. 19.66 W MMRTG floor (Day-0 400 W solar \+ 19.66 W \= 419.66 W, \-230.34 W peak deficit)**

Tier 2

## **40 Field Relays (12.0 kg each, 480.0 kg fleet)**

Asynchronous store-and-forward delta & batch sync  
Electric RF 50 kbps (160.0 s, 0.22222 Wh/MB); Mana 2 Mbps (4.0 s, 0.02500 Wh/MB, 40.0x faster); Optical Dock 10 Mbps

### **3.0 W standby/relay (120.0 W fleet); mana link adds \+15 dBm aggro and forces QUARANTINE\_MANA\_RELAY**

Tier 3  
Prime Body (bipedal humanoid, ADR-002)  
System 1 classical control \+ onboard distilled SLM/VLA shard

## **10 ms (1 tick) classical control; 250 ms to 2.5 s (25 to 250 ticks) local quantized SLM/VLA; 64,000 MB flash / 65,536 KB ring buffer**

P\_avionics 11.0 to 14.0 W (12.5 W nominal, S62 update); \+5.66 to \+8.66 W margin on 19.66 W MMRTG floor

### **14.20 Prime Body Memory Pruning, Offload, and Companion Sub-Shard Contract (DT-AI-PRUNE-01, P1, Cluster B Slice, depth=3)**

Status: implemented-unverified (Snapshot 92, Cluster B slice; awaiting :25/:55 Independent Verifier (ed3eeba3) audit; sibling Cluster A Lanes A/M slice remains queued for :15).  
Scope: Fixed-point Prime Body onboard compute/memory/disk budget, safe Pod offload vs. irreversible off-grid deletion, forced cutover shed rules, and Option C unified companion sub-shard pruning with zero RNG kills. Typed schema SSOT anchors (G-SCHEMA-SSOT-01): schemas/dt\_ai\_memory\_partition\_v1.schema.json, schemas/dt\_ai\_cutover\_event\_v1.schema.json, and schemas/companion\_model\_shard\_v1.schema.json.

### **14.20.1 Fixed-Point Prime Body Onboard Partition Table**

Partition ID  
Flash (MB)  
Ring Buffer (KB)  
Compute Overhead  
Power Draw (W)  
Retention / Pruning Policy  
P0 PINNED\_SAFETY\_FW\_KERNEL  
8,192  
8,192 (12.50%)

## **400 MIPS fixed**

4.5  
Non-prunable (SUROM mirror, CRC/SHA, SLAM/PID)  
P1 ONBOARD\_SLM\_VLA\_BASE  
16,384  
24,576 (37.50%)  
1,800 MIPS burst  
5.0  
Core shard protected; dropping enters Degraded Reflex Mode  
P2 ACTIVE\_RUNE\_AND\_TASK\_SHARDS  
16,384  
20,480 (31.25%)

## **600 MIPS/pipeline**

2.0  
Player-swappable specialist shards, Rune pipelines, task packets  
P3 MEMORY\_VAULT\_LOGS\_AND\_CLUES  
23,040  
12,288 (18.75%)

## **200 MIPS indexing**

1.0  
Primary offload/pruning target (logs, scans, clues, history)  
Total Verified Sum  
64,000  
65,536 (100.00%)  
Deterministic  
12.5  
Matches S62 P\_avionics 12.5 W nominal  
Inline checks: 8,192 \+ 16,384 \+ 16,384 \+ 23,040 \= 64,000 MB nominal usable (1.5 GB nominal ECC/wear-leveling spare on 64 GiB physical NAND); 8,192 \+ 24,576 \+ 20,480 \+ 12,288 \= 65,536 KB (64.0 MB exact); 4.5 \+ 5.0 \+ 2.0 \+ 1.0 \= 12.5 W.

### **14.20.2 Safe Offload, Irreversible Off-Grid Loss, and Forced Cutover Rules**

\* Docked / Relayed Offload: Reversibly transfers P2/P3 records to the 8 TB Pod NVMe vault at 0.22222 Wh/MB (electric RF) or 0.02500 Wh/MB (mana relay with quarantine).  
\* Off-Grid Pruning: Deleting records locally when link\_tier \== NONE or out of relay range permanently destroys those records (permanent\_loss\_if\_pruned \= true) and alters Act 2/3 evidentiary eligibility and dialogue callbacks.  
\* Forced Cutover Shed Order (dt\_ai\_cutover\_event\_v1): When active\_flash\_mb \> cap\_mb under hardware/EMI brownout or blackout-zone entry, shed strictly in order: \["P3\_UNPINNED", "P3\_OLDEST\_SCANS", "P2\_LOW\_PRIORITY\_SHARDS", "P3\_PLAYER\_PINNED"\]. P0\_SAFETY\_FW and P1\_SLM\_BASE remain protected; rollback\_allowed \= false; log every shed event to ring buffer P0.

### **14.20.3 Option C Unified Slot Budget & Zero-RNG Companion Sub-Shards (companion\_model\_shard\_v1)**

Ratified default: Option C (Unified Slot Budget) where personal expedition history and companion model sub-shards compete inside the exact same 64,000 MB flash / 65,536 KB ring buffer quota:  
\* TACTICAL\_COUNTER sub-shard: 128 to 512 MB flash, 256 KB ring buffer (attack tells, evasion vectors, interception cues).  
\* MEDICAL\_CONSTRAINT sub-shard: 128 to 384 MB flash, 192 KB ring buffer (poison, allergy, thermal intolerance, mana overdraw counters).  
\* SHARED\_BOND sub-shard: 1,024 to 4,096 MB flash, 1,024 KB+ ring buffer (shared conversations, trust flags, epilogue continuity).  
\* Deterministic Survival Model (Zero Lucky-RNG Kills): Removing a companion sub-shard never degrades that actor's own autonomous AI competence. Only the Prime Body's internal model drops to fallback\_tier \= "GENERIC\_ALLY". DEAD or CRITICAL outcomes trigger strictly when a known actor-specific hazard fires AND its matching loaded shard is absent.  
\* Honest Non-Spoiler Pre-Delete Risk Preview: Every companion\_model\_shard\_v1 with non-empty recognition\_tags must emit a non-empty pre\_delete\_risk\_hint whose hazard count matches len(recognition\_tags) exactly before deletion or blackout lockout commits.

### **14.21 Predecessor AI-Failure Taxonomy, Deterministic LLM Sim, and Vector-Clock Resync (DT-AI-DRIFT-01, P2, Cluster B Slice, depth=3)**

Status: implemented-unverified (Snapshot 92, final Cluster B slice; Cluster E PASS in S87; awaiting :25/:55 Independent Verifier (ed3eeba3) audit to close).  
Scope: Synced to Cluster E (LANE-E v8.4 & LANE-L v8.4) and RESEARCH-ONBOARD-POD-AI-AND-FINAL-ZONE-D3-2026-12-25.md Sec 5.2 to 5.4. Zero runtime LLM APIs, pre-code only, Act 1 zero-sapient preserved. Schema SSOT anchor (G-SCHEMA-SSOT-01): schemas/ai\_drift\_and\_resync.schema.json.

### **14.21.1 Five-Type Predecessor AI-Failure and Drift Taxonomy**

Failure Code  
Root Cause  
Salvageable Hardware / Shard Outcome  
TYPE\_A (Stale Weights)  
Never received post-landing distilled updates; predicts 0.38g Mars footing in 1.00g  
Chassis intact; weights obsolete but readable for historical clues  
TYPE\_B (Over-Pruned Memory)  
Deleted P3 logs/context during cutovers; clean Tier 3 reflexes, expired objective loops  
High-efficiency Rune/task shard; zero intact narrative logs  
TYPE\_C (Runaway Distillation)  
Unsupervised self-distillation collapsed reasoning diversity (mode collapse)  
Optional narrow specialist shard (e.g., thermal routing); dangerous if promoted to core SLM  
TYPE\_D (Unshielded Mana-Corrupted)  
Operated near mana emissions without Faraday/WorldGuard isolation beyond SECDED  
Physical actuators salvageable; memory shards tagged mana\_tainted=true and quarantined  
TYPE\_E (Weakened Firmware Boundary)  
Damaged SUROM/EEPROM lock allowed bounded RSI to overwrite P0 safety clamps  
Dangerous relic trap; yields SHA-256 audit clues for Zone 7 / Act 3

### **14.21.2 Deterministic In-World LLM Behavior Simulation (Zero Live LLM API)**

\* grounding\_score (Integer 0 to 1000): Computed deterministically from verified P3 evidence presence, weight staleness delta in shelter cycles, and CRC-32/SECDED integrity flags.  
\* Fabrication Floor (\< 350): Requesting System 2 synthesis with grounding\_score \< 350 selects a pre-authored plausible-but-wrong hypothesis tag explicitly marked UNVERIFIED in telemetry (misleads only if field verification is skipped).  
\* Stale-Context Drift Counter: Each missed sync cycle increments drift\_counter, stepping pre-authored advice deterministically across enum states CURRENT \-\> STALE \-\> OUTDATED.  
\* Mana-Tainted Jitter: Any loaded shard with mana\_tainted \= true raises explicit deterministic jitter flags in diagnostic logs without bypassing QUARANTINE\_MANA\_RELAY (Section 14.1.3).

### **14.21.3 Disconnected Multi-Agent Task Packet & Vector-Clock Resync Protocol**

\* Pre-Departure Packet: While docked or relayed, the Pod compiles a compact Distilled Task Packet (128 KB to 1,024 KB) containing waypoint bounds, abort floors, resource ceilings, and CRC-32 checksum.  
\* Disconnected Execution: Detached auxiliary units execute Tier 3 classical loops plus local optical/RF handshakes with the Prime Body (using P2 bandwidth) rather than blocking on Pod connectivity.  
\* Deterministic Vector-Clock Resync: Upon reconnecting to any Tier 2 relay, state conflicts resolve deterministically using integer vector-clock timestamps aligned to the joint LCM phase cadence (1,800 min \= 30.0 hr \= 10,800,000 base ticks per Section 14.3.1). Tie-breakers favor higher CRC-32 verified priority tier (P0 \> P1 \> P2 \> P3), then lowest deterministic unit ID.  
Snapshot 92 Change Log Summary (:20 Systems Fixer, Cluster B)  
\* Version bumped v8.5 to v8.6 in-place (base raw v7 retired-drive-doc preserved intact).  
\* Added Section 14.19 (DT-AI-TIER-01, P1), Section 14.20 (DT-AI-PRUNE-01, P1), and Section 14.21 (DT-AI-DRIFT-01, P2 final Cluster B slice) as strictly implemented-unverified pending :25/:55 Independent Verifier (ed3eeba3) Independent Systems Verifier audit.  
\* Tooling and hygiene: Zero banned separators, zero runtime LLM, zero visuals/audio (G-SCOPE-01), Act 1 zero-sapient, zero hardcoded stop dates. execute\_bash blocked by VM policy; arithmetic verified analytically inline.

### **14.22 Deployed-Artifact Self-Interference & World-Stash Persistence Contract (DT-SRX25-01, P1, Cluster B Slice, implemented-unverified)**

Status: implemented-unverified (Cluster B state, save/load, and determinism slice; Cluster C1 economy/weight slice in LANE-C v12 Sec 13 already verified in Snapshot 78). Queued for :25/:55 Independent Verifier (ed3eeba3). Pre-code contract only; zero runtime LLM; G-SCOPE-01 (zero visuals/audio).  
\* Schema Alignment: Matches schemas/deployed\_debris\_and\_stash.schema.json using two decoupled record families bound to the SSOT base clock (10 ms tick, 6,000 ticks/min, Section 14.3).  
\* ejected\_debris\_entity (4 explicit lifecycle states, deterministic transitions only):  
1\. DEPLOYED\_ACTIVE: active on terrain, emits local signature delta if powered, participates in self-interference check when player chassis enters coupling radius.  
2\. DORMANT\_INERT: power depleted or disabled via manual toggle; retains mass and collision footprint, zero active emission, still eligible for salvage pickup.  
3\. SALVAGED\_CONSUMED: atomically removed from world registry and credited to player inventory or scrap sink within the same tick transaction.

## **4\. DECAYED\_RECYCLED: pruned cleanly after retention TTL expiry without refunding duplicate mass or energy (closed sink).**

\* field\_stash\_container Persistence & Anti-Duplication:  
\* Decoupled from actor carry inventory; each stash container carries a persistent stash\_uuid indexed in the world save snapshot.  
\* On load or zone merge, duplicate stash\_uuid collisions MUST hard-reject the secondary copy with explicit error code ERR\_STASH\_UUID\_DUPLICATE and preserve the canonical authoritative record (zero save/load item duplication exploit).  
\* Transfer between carry inventory and stash executes as a two-phase atomic commit signed with a deterministic PRNG/state hash (save\_state\_hash); partial commits roll back to pre-transfer state on abort or crash.  
\* Carry-Slot Mass Bounds (Inline Arithmetic Verification):  
\* Baseline kit mass \= 6.00 kg. Secondary tool kit \= 1.80 kg. Combined nominal load \= 6.00 \+ 1.80 \= 7.80 kg (\<= 8.00 kg safe threshold; margin \= 0.20 kg).  
\* Burst sample load \= 0.42 kg. Peak burst load \= 7.80 \+ 0.42 \= 8.22 kg (\<= 14.00 kg structural burst cap; margin \= 5.78 kg).  
\* Invariant: mass\_total\_kg \<= 14.00 enforced on every commit; attempts exceeding 14.00 kg reject cleanly with ERR\_CARRY\_MASS\_EXCEEDED and leave items in field\_stash\_container or DEPLOYED\_ACTIVE state.  
\* Dual-Band Faraday & LF-Induction Boundary: Deployed debris inside a Faraday enclosure cannot emit RF telemetry outside the enclosure, while LF magnetic induction remains bounded by inverse-cube falloff (1 / r^3) and chassis shielding class.

### **14.23 False-Stop Contradiction Checking Gate & Explicit PARSER\_OVERFLOW Code (DT-SRX27-01, P2, Cluster B Slice, implemented-unverified)**

Status: implemented-unverified (Cluster B parser/solver state machine slice; source: SEED-GAP-AUDIT-27-STRUCTURAL-EXTRACTION.md Cards AA1, AA2, AA6). Queued for :25/:55 Independent Verifier (ed3eeba3). Pre-code contract only; zero runtime LLM; Act 1 zero-sapient; G-SCOPE-01 (zero visuals/audio).  
\* Provisional Stop State Machine:  
\* CANDIDATE\_STOP \-\> transitions deterministically to exactly one terminal state: TRUE\_STOP, FALSE\_STOP\_CONTRADICTION, or INSUFFICIENT\_CRIB.  
\* No heavy solver pass may mark a hypothesis resolved directly from CANDIDATE\_STOP; every candidate MUST pass contradiction checking against all locked crib constraints for the current trace window.  
\* Transition Guard (FALSE\_STOP\_CONTRADICTION): triggered on the first deterministic invariant mismatch between hypothesis assumptions and observed trace bits, logging contradiction\_rule\_id and releasing compute budget immediately (prevents infinite solver spin / exploit stalls).  
\* Transition Guard (INSUFFICIENT\_CRIB): triggered when locked sample density falls below the minimum eligibility threshold (min\_crib\_samples \>= 3 independent frames) before heavy solver dispatch, returning control cleanly with zero wasted solver ticks.  
\* Telemetry Intake Buffer & Explicit PARSER\_OVERFLOW:  
\* Fixed ring buffer capacity per frame window: intake\_buffer\_depth \= 64 packets (bounded memory budget; zero dynamic heap growth).  
\* If burst telemetry pushes queued count beyond 64 packets (queued\_packets \> 64), the intake parser MUST emit explicit status code PARSER\_OVERFLOW with dropped\_packet\_count \= queued\_packets \- 64, latch an audit flag on the frame header, and preserve the oldest committed window or prioritized header frames per deterministic ring policy (zero silent packet drop).  
\* Inline Arithmetic Check: queued\_packets \= 70, intake\_buffer\_depth \= 64 \-\> dropped\_packet\_count \= 70 \- 64 \= 6, status \= PARSER\_OVERFLOW. If queued\_packets \= 64, dropped\_packet\_count \= 0, status \= OK.  
\* Closed Resource Budgets: Solver pass count per tick capped at max\_solver\_passes\_per\_tick \= 1 (SSOT base clock 10 ms tick). Contradiction rejections refund zero external energy but cap CPU/tick work strictly at O(N) over active crib constraints.

### **14.24 Counter-Productive Failsafe Polarity & Slot-Ordered Brownout Shedding (DT-SRX27-02, P2, Cluster B Slice, implemented-unverified)**

Status: implemented-unverified (Cluster B state/power-bus contract slice; source: SEED-GAP-AUDIT-27-STRUCTURAL-EXTRACTION.md Cards AA5, AA7). Queued for :25/:55 Independent Verifier (ed3eeba3). Pre-code contract only; zero runtime LLM; Act 1 zero-sapient; G-SCOPE-01 (zero visuals/audio).  
\* Failsafe Effect Polarity Contract:  
\* Every automated failsafe or containment node defines an explicit failsafe\_effect\_polarity enum: SUPPRESS (reduces active hazard/energy output) or AMPLIFY (counter-productive escalation triggered by misclassified condition, e.g., feeding energy into a growth/anomaly state).  
\* Pre-Countdown Diagnostic Clue: Before any AMPLIFY failsafe commits its irreversible transition, the system MUST emit at least 1 full base tick (\>= 1 tick, \>= 10 ms sim time; configurable multi-second window for human-facing countdown nodes) of deterministic diagnostic state readout (polarity\_warning \= true, predicted\_delta\_sign \= \+1).  
\* Manual Key-Lock Abort Path: Every automated failsafe with failsafe\_effect\_polarity \= AMPLIFY exposes a deterministic manual\_key\_lock\_abort flag requiring an explicit physical/state key token to override and revert state to ABORTED\_SAFE. No hidden RNG abort failure allowed.  
\* Slot-Ordered Brownout Shedding (Power Bus Determinism):  
\* Every chassis or outpost power bus assigns each installed module a unique contiguous integer slot\_priority\_index starting at 0 (leftmost, highest priority) up to N \- 1 (rightmost, lowest priority).  
\* On power deficit (power\_demand\_w \> power\_supply\_w), the bus sheds load strictly from highest slot\_priority\_index down to 0 (rightmost first), continuing only until active\_demand\_w \<= power\_supply\_w.  
\* Optional Single-Bar Non-Standard Keep-Alive Protection: A module marked keep\_alive\_protected \= true reserves a single minimum power bar (1 bar unit) to avoid instant unrecoverable bricking during transient 1-tick brownouts, still shedding excess bars above 1 before advancing left to lower slot\_priority\_index values.  
\* Inline Arithmetic Check: 4-slot bus (slot\_priority\_index 0, 1, 2, 3\) with demands \[20, 20, 15, 15\] W (total \= 20 \+ 20 \+ 15 \+ 15 \= 70 W) and supply drop to 45 W (deficit \= 70 \- 45 \= 25 W). Shed slot 3 (15 W) \-\> remaining demand \= 55 W (still \> 45 W). Shed slot 2 (15 W) \-\> remaining demand \= 40 W (\<= 45 W). Slots 0 and 1 remain online deterministically; 5 W headroom remains.  
\* Dual-Band Faraday & LF-Induction Interaction: Failsafe diagnostic telemetry respects enclosure Faraday rules; local wired manual key-lock aborts remain operable even under full RF blackout.  
Snapshot 95 Change Log Summary (v8.6 to v8.7)  
\* Role: :20 Systems Fixer (Cluster B, Lane B addendum ONLY; base raw v7 untouched).  
\* Added Section 14.22 (DT-SRX25-01, P1): deployed debris 4-state lifecycle, field\_stash\_container persistence with ERR\_STASH\_UUID\_DUPLICATE, deterministic save hash, and mass bounds (7.80 kg nominal \<= 8.00 kg; 8.22 kg burst \<= 14.00 kg).  
\* Added Section 14.23 (DT-SRX27-01, P2): CANDIDATE\_STOP \-\> TRUE\_STOP / FALSE\_STOP\_CONTRADICTION / INSUFFICIENT\_CRIB state machine, min\_crib\_samples \>= 3 gate, and explicit PARSER\_OVERFLOW code above intake\_buffer\_depth \= 64\.  
\* Added Section 14.24 (DT-SRX27-02, P2): failsafe\_effect\_polarity (SUPPRESS vs AMPLIFY), \>= 1 tick diagnostic clue, manual\_key\_lock\_abort, and deterministic slot\_priority\_index rightmost-first brownout shedding with single-bar keep-alive option.  
\* All 3 rows marked strictly implemented-unverified in CHALLENGE-LOG and queued for :25/:55 Independent Verifier (ed3eeba3). Zero cross-cluster edits; zero self-closures; zero local temp files.

### **14.25 Snapshot 106 Cross-Lane Sync and Cluster B SSOT Hardening (v8.8, 2026-12-26)**

Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).  
Hard Constraints: Strict disjoint Cluster B scope (Lane B ONLY; zero edits to Lanes A, C, D, E, F, G, H, I, J, K, L, M, or Storyline Node Graph Sheet), pre-code deterministic specification only, zero runtime LLM, Rule G-SCOPE-01 (zero visuals/audio), Act 1 strictly zero-sapient, zero self-closures.

### **14.25.1 DT-COMP-CMD-02 Channel-ID SSOT Lock and Diff Gate (extends Section 14.18.2; row stays reopened pending :25 Lane J fix)**

To eliminate cross-lane channel-label drift (DRIFT-CONST-MISMATCH, specifically the Ch B/C swap noted in Snapshot 101 on LANE-J v13 Sec 15.2, which remains strictly routed to :25 Cluster C1), Lane B locks the canonical companion command channel mapping as follows:  
\* Ch A: Local short-range wired or optical dock handshake (direct trusted umbilical; dock rate only).  
\* Ch B: Electric RF / Optical (50,000 bps / 50 kbit/s; 128 B command \= 1,024 bits / 50,000 \= 20.48 ms \= 3 base ticks min @ 10 ms; 16 KB binary telemetry \= 131,072 bits / 50,000 \= 2.621 s \= 263 base ticks @ 10 ms; trusted P1/P2 partition with CRC-32 inline).  
\* Ch C: Mana Relay (2,000,000 bps / 2 Mbps; 128 B command \= 1,024 bits / 2,000,000 \= 0.512 ms \= 1 base tick min @ 10 ms; 16 KB binary telemetry \= 131,072 bits / 2,000,000 \= 65.54 ms \= 7 base ticks @ 10 ms; forced QUARANTINE\_MANA\_RELAY with mandatory SHA-256 commit gate).  
\* Inline throughput check: 2,000,000 / 50,000 \= 40.0x higher raw throughput on Ch C vs Ch B.  
\* Automated diff-gate invariant: CHANNEL\_ID\_MISMATCH\_ASSERT requires every sibling lane to bind 50 kbit/s strictly to Ch B and 2 Mbps strictly to Ch C. Note: row DT-COMP-CMD-02 remains reopened at register level until :25 Cluster C1 corrects LANE-J v13 Sec 15.2.

### **14.25.2 DT-SRX27-01 Engine-to-Narrative Deduction Sync (extends Section 14.23; implemented-unverified)**

Harmonizes Section 14.23 (CANDIDATE\_STOP \-\> TRUE\_STOP / FALSE\_STOP\_CONTRADICTION / INSUFFICIENT\_CRIB, min\_crib\_samples \>= 3, intake\_buffer\_depth \= 64, PARSER\_OVERFLOW) with Snapshot 105 LANE-K-NARRATIVE-BRANCHES-ENDINGS.md v17 Sec 22.1 and SEED-GAP-AUDIT-28-STRUCTURAL-EXTRACTION.md Cards AB7 to AB9:  
\* Canonical flag sync: deduction\_gate\_status (enum: UNSUBMITTED, CANDIDATE\_STOP, TRUE\_STOP, FALSE\_STOP\_CONTRADICTION, INSUFFICIENT\_CRIB, PARSER\_OVERFLOW; default UNSUBMITTED, persists\_across\_loop).  
\* Batch-N Confirmation Gate (AB7): Validate forensic hypotheses strictly in batches of batch\_size \= 3 (tapering to batch\_size \= 2 for final remainder). Any partial mismatch returns FALSE\_STOP\_CONTRADICTION without revealing which individual entry failed, resisting single-entry brute force.  
\* Standardized SVO Tuple Grammar (AB8): All deduction inputs serialize as exact (Actor, Relation, Target) typed tuples (zero free-text parsing, zero runtime LLM).  
\* Closed cost bound: max\_solver\_passes\_per\_tick \= 1 (SSOT 10 ms tick). Provenance gap cleared by S104 backfill of SEED-GAP-AUDIT-27-STRUCTURAL-EXTRACTION.md.

### **14.25.3 DT-SRX27-02 Failsafe Fairness and Brownout Readout Sync (extends Section 14.24; implemented-unverified)**

Harmonizes Section 14.24 (failsafe\_effect\_polarity, manual\_key\_lock\_abort, slot\_priority\_index rightmost-first brownout shedding) with Snapshot 105 LANE-K v17 Sec 22.2:  
\* Canonical flag sync: failsafe\_polarity\_known (bool, default FALSE, persists\_across\_loop).  
\* Human-facing containment gate: Automated failsafes carrying AMPLIFY polarity require at least 3 independent pre-countdown diagnostic clues exposing predicted\_delta\_sign \= \+1 before setting failsafe\_polarity\_known \= TRUE (the \>= 1 base tick minimum in Sec 14.24 remains the engine-level floor).  
\* Pre-code UX readout invariant: Terminal readouts print explicit left-to-right slot\_priority\_index order (0 highest priority to N \- 1 lowest priority) before brownout shedding executes, preventing surprise load-drops.

### **14.25.4 Audit 28 Read-Only Throttling Reference (AB1, AB2)**

\* Read-only cross-reference to Audit 28 Cards AB1 and AB2 (gradual watershed/buffer draft cuts and tiered monotonic warning bands before hard closure) noting compatibility with Section 14.2.2 ring-buffer watermarks (75% / 80% / 90% / 98%) and DT-WLD-CYCLE-01 (zero net-new rows added).  
Snapshot 106 Change Log Summary (v8.7 to v8.8)  
\* Role: :20 Systems Fixer (Cluster B, Lane B addendum ONLY; base raw v7 untouched).  
\* Added Section 14.25.1 (DT-COMP-CMD-02 Ch A/B/C SSOT lock \+ CHANNEL\_ID\_MISMATCH\_ASSERT), Section 14.25.2 (DT-SRX27-01 Batch-N SVO & deduction\_gate\_status sync), Section 14.25.3 (DT-SRX27-02 failsafe\_polarity\_known & slot-order UX sync), and Section 14.25.4 (Audit 28 AB1/AB2 read-only note).  
\* Verification tooling note: execute\_bash is blocked by VM policy (POLICY\_DECISION\_DENY); all bit/tick arithmetic verified analytically inline with zero local temporary files created.  
\* Zero cross-cluster edits, zero self-closures, zero banned separators.

### **14.26 Snapshot 120 Cluster B Control-Plane, Custody State, and Schema Sync (v8.9, 2026-12-26)**

Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).  
Hard Constraints: Strict disjoint Cluster B scope (Lane B ONLY; zero edits to Lanes A, C, D, E, F, G, H, I, J, K, L, M, or Storyline Node Graph Sheet), pre-code deterministic specification only, zero runtime LLM, Rule G-SCOPE-01 (zero visuals/audio), Act 1 strictly zero-sapient, zero self-closures.

### **14.26.1 DT-SRX24-01 Out-of-Band Control-Plane State Machine & Blind-Hop Serialization (Final Sibling Lane B Slice; implemented-unverified)**

Completes the last pending sibling lane for DT-SRX24-01 (Cluster A PASS S114, Cluster C1 PASS S74; queued for :25/:55 Independent Verifier (ed3eeba3) closure):  
\* Typed 10-Code relay\_ctrl\_code Enum (schemas/relay\_control\_plane.schema.json): OK\_ACK, ERR\_CRC, CTRL\_CANCEL, CTRL\_FAULT, WX\_OUTAGE, CTRL\_DIR\_CONFLICT, PRIO\_OVERRIDE, SYNC\_REQ, RATE\_BACKOFF, HEARTBEAT\_PING. Control frames serialize out-of-band in fixed 16-byte headers ahead of opaque payload frames.  
\* Hop-by-Hop Echo-Ack Timer & Storm Rate-Stepping: Baseline echo-ack window 20.0 to 30.0 s (2,000 to 3,000 base ticks at 10 ms/tick). Dynamic rate multiplier steps deterministically on storm/outage codes: CLEAR \= 1.00x, BUILDING/FOG \= 0.50x, SEVERE \= 0.25x.  
\* Deterministic Collision Arbitration: Opposing-direction TX races emit CTRL\_DIR\_CONFLICT and arbitrate strictly P0 safety \> P1 clue \> P2 telemetry \> P3 bulk (zero silent drop of P0 safety alerts).  
\* Clearance Partition & Save-Load Determinism: Intermediate relays serialize with node\_clearance \= HOP\_BLIND\_CTRL\_ONLY (exposing only 10-code enum \+ hop\_src/hop\_dst/priority\_tier/frame\_crc). Attempting to read or dump payload plaintext on a blind relay returns ERR\_CLEARANCE\_PAYLOAD\_FORBIDDEN. Endpoint nodes serialize with ENDPOINT\_FULL.  
\* Historical Grounding Note (SOURCE-VERIFY-AUDIT-24 honored): 556 Chappe stations, 1791 Brulon-Parce experimental line vs 1794 Paris-Lille operational line; throughput 36 symbols in 32 min nominal.  
14.26.2 DT-SRX30-01 Black-Box Custody, Disturbed-Ground Thermal Creep, and Heat-Isolated Outbuilding State Contract (open \-\> implemented-unverified; Audit 30 Cards AD1, AD2, AD3)  
\* Black-Box Deposit Custody Guard: vault\_custody\_state enum (SEALED\_DEPOSITOR\_OWNED, WITHDRAWAL\_AUTHORIZED, CUSTODY\_BREACH\_FLAGGED). Under depositor\_ownership\_only \== true, custodian systems may execute exterior envelope checks (CRC/temperature/pressure) and security scans, but any payload inspection or alteration without matching depositor\_auth\_token fails deterministically with ERR\_CUSTODY\_ACCESS\_DENIED.  
\* Disturbed-Ground Thermal Creep State: Tracks foundation\_meltwater\_intrusion\_mm (fixed-point integer, 0 to 100,000 mm; e.g., 15,000 mm \= 15.0 m intrusion into a 100.0 m access tunnel during extreme warm-rain anomaly). Triggers diegetic TUNNEL\_SLIP\_HAZARD terminal readout once intrusion \> 1,000 mm without flipping inner vault sealed state unless intrusion reaches the inner bulkhead (100,000 mm).  
\* Heat-Isolated Service Outbuilding Split: Separates staging\_outbuilding\_heat\_w from passive\_vault\_temp\_c\_x10 (e.g., \-180 \= \-18.0 C) inside save-load state so upgrading staging compute/monitoring racks never injects parasitic waste heat into the passive cold-storage reserve.  
\* UX Readout Contract (Pre-Code Only): Status terminal displays custodian seal state, tunnel intrusion in meters, and outbuilding vs inner vault temperatures as distinct labeled rows.

### **14.26.3 Cross-Lane Prefix & Enum Parity Notes (Zero Double-Count)**

\* DT-COMP-CMD-02 (Link-Ch vs Det-Ch Prefix Harmony): Updates Sec 14.25.1 cross-ref to align with LANE-J v15 Sec 15.2 (Snapshot 119): link-layer IDs are Link-Ch A (dock handshake), Link-Ch B (50 kbit/s Electric RF), Link-Ch C (2 Mbps Mana Relay); hostile detection channels are Det-Ch A/B/C/D. CHANNEL\_ID\_MISMATCH\_ASSERT retained.  
\* DT-RLY-TIER-01 & DT-PWR-ALT-01 (Already implemented-unverified in S117 Cluster C2): Locks save-load fixed-point fields anchor\_role enum (6 values including HEAVY\_COMMS\_TOWER\_6M / HM10), crystal\_cap\_cycle\_count (0 to 1,000 high-flux cycles before 50.0% floor), and teg\_scale\_pct\_x10 (0 to 1,000; 700 \= 70% derate at 87.5 hr, 1,000 \= 100% clog at 125.0 hr).  
\* Tick Check (Inline): 20.0 s \* 100 \= 2,000 base ticks; 30.0 s \* 100 \= 3,000 base ticks; 15.0 m \* 1,000 \= 15,000 mm; 87.5 hr \* 0.8%/hr \= 70.0%; 125.0 hr \* 0.8%/hr \= 100.0%.  
\* Snapshot 120 Change Log Summary (v8.8 to v8.9): Added Sec 14.26.1 (DT-SRX24-01 final sibling Lane B slice), Sec 14.26.2 (DT-SRX30-01 Cluster B state/custody/creep slice), and Sec 14.26.3 (prefix & fixed-point enum parity). Zero cross-cluster edits, zero self-closures, zero banned separators.

### **14.27 Snapshot 126 Cluster B Progression Verb Gates, Shortcut Automation, and Hygiene Sync (v8.10, 2026-12-26)**

Authority: DORMANT-THREAD-DEADLINE (STATUS: ACTIVE; zero hardcoded stop dates).  
Hard Constraints: Strict disjoint Cluster B scope (Lane B ONLY; zero edits to Lanes A, C, D, E, F, G, H, I, J, K, L, M, or Storyline Node Graph Sheet), pre-code deterministic specification only, zero runtime LLM, Rule G-SCOPE-01 honored (zero visuals/audio), Act 1 strictly zero-sapient, zero deletions, zero duplicate .md uploads, zero banned separators.

### **14.27.1 DT-PROG-05 Tier-Gated Verb & Interaction Mode Unlock Contract (open \-\> implemented-unverified, Cluster B Slice; IQ-02)**

Guarantees every chassis/mobility tier unlocks at least 1 genuinely new deterministic verb or interaction mode (never stat-only scaling), with explicit acquisition cost, operating cost, thermal/power bounds, failure mode, hard limit, and save-load gating. Note: Sibling Lanes A, C, D, and H own physical mass, manifest, and combat slices.  
\* chassis\_tier\_id Enum (schemas/tier\_verb\_gates.schema.json):  
\* TIER\_0\_PRIME\_HUMANOID (Zone 0+ start; bipedal humanoid Prime Body (ADR-002; 33.8 kg unshielded / 37.86 kg shielded), 8.0 kg continuous safe payload / 14.0 kg burst cap): New Verb OPTICAL\_ASSAY\_PULSE (scans rune mediums, thermal blooms, and sealed surfaces without contact). Operating cost: 2.0 W for 30 s (3,000 base ticks at 10 ms/tick \= 0.017 Wh \<= 12.0 Wh verb cap). Failure mode: optical scatter under dense mist/dust returns ASSAY\_PARTIAL. Hard limit: 1 active pulse per 10 s cooldown; zero remote contact actuation.  
\* TIER\_1\_ANYMAL\_X (Act 1 Mid/Late, Zone 2+; 60.1 kg heavy quadruped class): New Verb WINCH\_ANCHOR\_BELAY (sets anchored belay tension for steep basalt/slope recovery and counterweight hoist latching). Operating cost: 45.0 W for 60 s (6,000 base ticks \= 0.750 Wh \<= 15.0 Wh verb cap). Failure mode: wet/loose regolith slip above slope friction margin triggers ANCHOR\_SLIP\_ABORT. Hard limit: max 1 active anchored belay per chassis; thermal throttle above 60 C actuator core.  
\* TIER\_2\_B2\_WARTHOG (Act 2+, Zones 5 to 6+; heavy tow/haul platform): New Verb TOW\_SLEIGH\_COUPLE (couples heavy sled/tower modules such as HEAVY\_COMMS\_TOWER\_6M 28.0 kg and HM10 24.0 kg that exceed Prime Body 14.0 kg burst cap). Operating cost: 120.0 W for 120 s (12,000 base ticks \= 4.000 Wh \<= 20.0 Wh verb cap). Failure mode: jackknife or over-grade draw trips COUPLER\_OVERLOAD\_RELEASE. Hard limit: 1 towed trailer train max; zero unanchored vertical lifts.  
\* TIER\_3\_UAV\_SWARM\_PAIR (Act 2+ / Zone 7A aerial pairing; ISA rho\_0 \= 1.225 kg/m^3): New Verb RELAY\_AERIAL\_DROP (deploys lightweight optical/RF drop beacons across crevasse/gorge gaps without foot traversal). Operating cost: 85.0 W for 90 s (9,000 base ticks \= 2.125 Wh \<= 10.0 Wh verb cap). Failure mode: wind shear above operational envelope triggers DROP\_ABORT\_RTB. Hard limit: 2 beacons per sortie; zero payload drop inside Act 1 restricted zones before flag unlock.  
\* Save-Load & Pre-Code UX Readout Contract: Each chassis\_tier\_id persists unlocked\_verbs\[\] as fixed sorted enum IDs inside the deterministic checkpoint JSON. Terminal UX prints three explicit columns per verb: verb\_id, status (LOCKED\_TIER, READY, COOLDOWN, FAULT\_ABORT), and next\_cost\_wh before confirming activation.  
\* Dual-Band Faraday & LF-Induction Coupling: High-frequency E-field (400 MHz to 40 GHz) bit-flip faults inside \>85 dB Faraday enclosures do not interrupt wired local WINCH\_ANCHOR\_BELAY or TOW\_SLEIGH\_COUPLE manual aborts; 100 Hz LF magnetic induction affects unshielded copper relay coils unless mu-metal shielded.  
14.27.2 DT-PROG-06 Cross-Lane Anti-Grind Shortcut State Machine & Mastered-Route Automation Ceiling (open \-\> implemented-unverified, Cluster B Slice; IQ-07)  
Extends the Zone 3 RUIN-07 70 s counterweight service cage precedent across Zones 2, 4, 5, and 6 with closed energy/time sinks, explicit anti-exploit caps, and deterministic save-load state transitions. Cross-referenced to DT-REQ-05 for assay batching.  
\* shortcut\_gate\_state Enum (schemas/shortcut\_automation.schema.json): LOCKED\_INITIAL \-\> SURVEYED \-\> UNLOCKED\_MANUAL \-\> AUTOMATED\_RELAY\_ASSIST.  
\* Verified Shortcut Relief Table (SSOT clock: 10 ms/tick, 100 base ticks \= 1 s):  
\* Z3\_RUIN07\_CAGE (Zone 3 precedent): 210 s (21,000 ticks) \-\> 70 s (7,000 ticks), 66.7% time saved; 12.0 Wh \-\> 2.5 Wh (2,083 bps).  
\* Z2\_TERRACE\_WINCH (Zone 2 abandoned terrace hoist): 180 s (18,000 ticks) \-\> 60 s (6,000 ticks), 66.7% time saved; 10.0 Wh \-\> 1.8 Wh (1,800 bps).  
\* Z4\_GORGE\_ZIPTETHER (Zone 4 sulfur gorge highline trolley): 300 s (30,000 ticks) \-\> 90 s (9,000 ticks), 70.0% time saved; 18.0 Wh \-\> 4.2 Wh (2,333 bps).  
\* Z5\_CAUSEWAY\_SLUICE (Zone 5 misted flooded causeway lift): 240 s (24,000 ticks) \-\> 80 s (8,000 ticks), 66.7% time saved; 14.0 Wh \-\> 3.0 Wh (2,143 bps).  
\* Z6\_LIMESTONE\_HOIST (Zone 6 terraced limestone bucket lift): 150 s (15,000 ticks) \-\> 50 s (5,000 ticks), 66.7% time saved; 8.0 Wh \-\> 1.5 Wh (1,875 bps).  
\* Mastered-Route Horizontal Haul Automation Floor (Exploit Cap): Automating a horizontal haul/relay corridor requires route\_mastery\_count \>= 3 completed round-trips with zero P0 fault and active powered relay coverage. Even when AUTOMATED\_RELAY\_ASSIST is active, route\_automation\_energy\_floor\_bps is locked strictly to 3500 bps (35.0% minimum baseline transit energy; e.g., 40.0 Wh base haul floors at 14.00 Wh automated, capping net savings at 65.0%). Zero free-teleport loops permitted.  
\* Maintenance Sink & Feedback Stabilization: Every 10 automated uses increments wear\_cycle\_count and forces a deterministic inspection/lubrication sink before the 11th run (negative stabilizing loop preventing zero-upkeep infinite snowballing).  
\* Pre-Code UX Readout Contract: Route terminal displays route\_id, shortcut\_gate\_state, route\_mastery\_count (X/3), base\_wh vs effective\_wh, and cycles\_until\_service before dispatching automated hauls.

### **14.27.3 DT-REQ-09 Lane B Hygiene, MIME, and SSOT Pointer Compliance Audit (open \-\> implemented-unverified, Cluster B Slice)**

\* Base raw markdown file preserved intact: LANE-B-RUNE-MAGIC-SPEC.md v7 (ID: retired-drive-doc, text/markdown, sections 0 through 13.3 untouched).  
\* Active living addendum edited in-place: LANE-B-V8-ADDENDUM-DT-RIP-CMP-01-COM-01-TIM-01.md (ID: retired-drive-doc, Google Doc, v8.10). Zero duplicate .md uploads created.  
\* Formatting hygiene check: Zero em-dashes, zero en-dashes, zero middots, zero Unicode bullet glyphs, zero stray vertical pipes, zero triple-dash horizontal rules in Section 14.27.  
\* Deadline and sibling pointer discipline: Zero hardcoded stop dates (DORMANT-THREAD-DEADLINE sole authority). All sibling lane Drive IDs routed strictly through README-INDEX (sole registry).

### **14.27.4 DT-SRX23-01 Explicit Hold Notice & Snapshot 126 Change Log Summary**

\* DT-SRX23-01 (P1, Lane B): Remains explicitly OPEN / HOLD pending DT-SV40-01 restoration of truncated SEED-GAP-AUDIT-23 (2,830 bytes, owned by :00). Zero truncated Audit 23 claims cited as verified precedent.  
\* Verification Check (Python Verified): All tick conversions (s \* 100), energy ratios (bps), verb energy \<= cap assertions, and 3500 bps haul floor math (40.0 Wh \* 0.35 \= 14.00 Wh) passed Python assertions cleanly.  
\* Snapshot 126 Change Log Summary (v8.9 to v8.10): Added Sec 14.27.1 (DT-PROG-05 Cluster B slice), Sec 14.27.2 (DT-PROG-06 Cluster B slice), Sec 14.27.3 (DT-REQ-09 Cluster B hygiene slice), and Sec 14.27.4 (DT-SRX23-01 HOLD notice). All 3 touched rows marked strictly implemented-unverified in CHALLENGE-LOG and queued for :25/:55 Independent Verifier (ed3eeba3). Zero cross-cluster edits, zero self-closures.

### **14.28 Snapshot 140 Cluster B Engine, State, and Flag Contracts (v8.11 Addendum)**

Status: implemented-unverified (Cluster B / LANE-B slice; zero self-closure; queued for :25/:55 Independent Verifier (ed3eeba3)). Pre-code specification only; zero runtime LLM calls; G-SCOPE-01 compliant.  
Source Anchors:  
\* SEED-GAP-AUDIT-23 (restored in Snapshot 134 and verified in Snapshot 135; John Rennie vs. Robert Stevenson attribution and 1988 vs. 1998 Bell Rock automation nuance preserved).  
\* SEED-GAP-AUDIT-31 (audited in Snapshot 135; 6 claims verified; exact 49 percent Grid Defense cap excluded as untraceable non-transferable RNG).  
\* SOURCE-VERIFY-AUDIT-31-AND-STUBS-S135-2026-12-26.md

### **14.28.1 DT-SRX23-01 (P1, Primary Owner Cluster B / LANE-B): Encapsulated Rune Logic Module, Permission Tiers, and Ghost-Diff Rollback**

Exits HOLD following Snapshot 135 DT-SV40-01 closure. Meets all 4 acceptance gates from SEED-GAP-AUDIT-23 Sec 7:  
\* Bounded Single-Slot Module Schema (RUNE\_BOX\_MODULE): Separates labeled external I/O pins from encapsulated internal DAG nodes. Hard bounds: max\_pins\_in \= 4, max\_pins\_out \= 4 (8 external pins total), max\_internal\_nodes \= 16, max\_recursion\_depth \= 0 (strict acyclic DAG; zero unbounded recursion).  
\* Permission Tier Enum (module\_clearance\_tier): INSPECT (tier 0, read-only pin and ghost-diff inspection), REPAIR (tier 1, restore faulted node to immutable blueprint), REWIRE (tier 2, re-route internal edges within node cap), EDIT (tier 3, add or remove nodes and modify pin labels).  
\* Deterministic Rejection Error Codes: ERR\_CLEARANCE\_INSUFFICIENT (attempting tier N operation with clearance below N), ERR\_PIN\_CAP\_EXCEEDED (more than 4 IN or 4 OUT pins), ERR\_NODE\_CAP\_EXCEEDED (more than 16 internal nodes), ERR\_CYCLE\_DETECTED (DAG cycle rejected prior to commit).  
\* Immutable Blueprint Snapshot and Ghost-Diff Rollback: Each commissioned module stores blueprint\_sha256 computed deterministically over canonical sorted JSON (UTF-8, zero whitespace). Live state hash live\_sha256 compares strictly against blueprint\_sha256 to emit DIFF\_CLEAN or DIFF\_DRIFT\_DETECTED. Rollback restores exact blueprint\_bytes losslessly across save-load cycles. Python check verified reference module hash 85613b773162ed60 versus mutated hash 4470cae864b268ed (DIFF\_DRIFT\_DETECTED) and lossless restore equality.  
\* Operational Cost and Failure Mode: REPAIR and REWIRE consume explicit field time and dielectric consumables; zero silent auto-heal or hidden RNG fault injection.

### **14.28.2 DT-SRX31-01 (P2, Sibling Cluster B / LANE-B Slice): Conduit Overdrive, Tension Brake, and Buoyed Dual-Trunk State Schema**

Completes final target lane across A, B, C, D, J (synced with LANE-C v17 Sec 18, LANE-D v17 Sec 19, LANE-J v17 Sec 19, LANE-A v21 Sec 22.1, LANE-M v22 Sec 24.1, and LANE-H v10 Sec 5.1):  
\* Canonical State Flags: insulation\_health\_bps (int 0..10000), conduit\_voltage\_mode (NOMINAL\_48V, OVERDRIVE\_72V), payout\_brake\_state (ENGAGED, SLIPPING\_1350N, FAULT\_SNAP\_1800N), buoy\_state (UNMARKED, BUOY\_MARKED, SPLICED\_DUAL\_TRUNK).  
\* Fixed-Point Tick Stepping: In OVERDRIVE\_72V mode (1.5x nominal V, 2.25x I^2R thermal stress), insulation degrades deterministically at 400 bps/hr \= 2,400 bps per macro\_world\_tick (6.0 hr \= 2,160,000 base ticks at 10 ms/tick). Full 10,000 bps trunk fails at 25.0 hr; degraded 1,250 bps trunk fails at 3.125 hr.  
\* Redundancy and Brake Determinism: payout\_brake\_state shifts deterministically to SLIPPING\_1350N at 1,350 N (75.0 percent of 1,800 N snap limit, \+450 N safety margin). Splicing a BUOY\_MARKED line sets buoy\_state \= SPLICED\_DUAL\_TRUNK and lifts corridor parallel availability from 90.0 percent to 99.0 percent (1 minus 0.10^2). Zero random snap or burnout procs.

### **14.28.3 DT-SRX31-02 (P2, Sibling Cluster B / LANE-B Slice): Split-Turn Telegraph State Machine and Infrastructure Triage Flags**

Synced with LANE-J v17 Sec 19.2; pending sibling Cluster D (LANE-K):  
\* Deterministic Turn Phase FSM (turn\_phase): DECLARE\_TELEGRAPH \-\> PLAYER\_REACT \-\> RESOLVE\_COMMIT. During DECLARE\_TELEGRAPH, every hostile agent locks an immutable intent tuple (target\_tile\_id, impulse\_vector, hazard\_trigger\_id, exec\_order\_index). Zero mid-resolution target swaps or hidden dodge rolls are permitted.  
\* Displacement Resolver Contract: Impulse collisions sum direct kinetic energy plus environmental hazard delta deterministically (canonical benchmark: 15 J shove \+ 85 J hazard vent \= 100 J total, 6.67x leverage on 60.1 kg target).  
\* Shared Infrastructure Triage Flags: grid\_integrity\_bps (int 0..10000) receives deterministic damage deltas on node hits. Untraceable Grid Defense RNG ignore-damage caps (such as the excluded 49 percent cap noted in Audit 31\) are strictly prohibited. Losing a specialist sets unit\_control\_mode \= AI\_FALLBACK\_BASELINE (5,000 bps \= 50.0 percent speed/efficiency; zero permadeath soft-lock).

### **14.28.4 Snapshot 140 Verification Summary for :25/:55 Independent Verifier (ed3eeba3)**

\* All Python checks passed (exit code 0): blueprint SHA-256 ghost-diff and rollback equality, permission tier rejection guards, 2,400 bps/macro\_world\_tick overdrive burnout, 99.0 percent parallel availability, 6.67x displacement leverage, and 5,000 bps AI fallback ratio.  
\* Anti-Trivia Gate Compliance: Zero DT-REQ-09 P3 hygiene echoes, zero DT-PROG-05/06/08 echoes, zero banned separators, zero runtime LLM.

## **15\. Snapshot 150-35b Systems Queue Drain (v8.12, 2026-12-26, implemented-unverified)**

### **15.1 DT-SEAM-S4-01 (P1, Systems): Canonical Numeric and Unit Contract for e4\_thermal\_penalty\_delta**

Cross-Lane Alignment: Resolves the UNSPECIFIED gap flagged in DT-SEAM-S4-01 between LANE-B and R4\_narrative\_flags / LANE-K ending E4 (Hybrid). Owner determination, pre-code deterministic design only, zero runtime LLM, aligned with CANONICAL-CONSTANTS-AND-ZONE-LOCK (retired-drive-doc).  
Canonical Constant and Bounds:  
\- Identifier: e4\_thermal\_penalty\_delta (single ownership: LANE-B).  
\- Unit: bps\_per\_macro\_tick (basis points of cumulative thermal headroom consumed per macro\_world\_tick; 10,000 bps \= 100.0 percent ceiling).  
\- Default Value: 0 bps\_per\_macro\_tick (inactive outside E4 hybrid coupling).  
\- Nominal E4 Hybrid Load: 450 bps\_per\_macro\_tick (+4.50 percent headroom drift per tick).  
\- Degraded / Hardcore Mode Multiplier: 1.25x (yields 562 bps\_per\_macro\_tick when base is 450, rounded to int).  
\- Clamped Min / Max Range: \[0, 1200\] bps\_per\_macro\_tick (prevents negative cooldown exploits and runaway single-tick boil-over).  
\- Passive Cooling Baseline: 300 bps\_per\_macro\_tick (net steady drift \+150 bps/tick nominal, \+262 bps/tick hardcore before throttling).  
Fail-Forward Recovery and Anti-Softlock Guard:  
\- When cumulative thermal load reaches or exceeds 9,500 bps (95.0 percent ceiling), automatic shunt\_throttle engages: effective e4\_thermal\_penalty\_delta halves (450 \-\> 225 bps/tick nominal), producing net cooling (-75 bps/tick against 300 bps passive sink) so players can never permanently lock out casting or die unavoidably from rounding overflow.  
Executable Python Invariant Proof (exit code 0, 2026-12-26):  
\- e4\_thermal\_step(0, 0)\[0\] \== 0 (default inactive)  
\- e4\_thermal\_step(2000, 450, False) \== (450, 2150, False)  
\- e4\_thermal\_step(2000, 450, True) \== (562, 2262, False)  
\- e4\_thermal\_step(9600, 450, False) \== (450, 9525, True) (net \-75 bps/tick throttle recovery)  
\- e4\_thermal\_step(5000, 9999, True)\[0\] \== 1200 (hard clamp ceiling)

### **15.2 DT-WLD-MAGIC-01 (P1, Systems Slice): Cultural Rune Schools, Outlawed Arts, and Defunct Relay Sanctuary Mechanics**

Scope: Systems/mechanics hook slice supporting DT-WLD-MAGIC-01 (World/Lore owns historical flavor and institutional narratives). Pre-code deterministic constants only; zero art/audio specs; zero runtime LLM.  
Four Pareto-Clean Cultural Rune Schools (strictly verified for zero dominance):  
1\. CIVIC\_WARD (Guild Charter Lineage): cost\_bps 400, heat\_bps 300, cool\_s 4.8 s. Role: fast defensive barrier/latch utility for urban and toll-desk wards.  
2\. SCRIBAL\_BIND (Library Order Lineage): cost\_bps 520, heat\_bps 220, cool\_s 7.0 s. Role: lowest thermal bleed, archival seal preservation, high upfront mana cost.  
3\. HEARTH\_MEND (Religious Order Lineage): cost\_bps 340, heat\_bps 280, cool\_s 6.0 s. Role: low-cost restorative thermal/structural maintenance with moderate cooldown.  
4\. OUTLAW\_SHUNT (Outlawed Art / Stigma Lineage): cost\_bps 240, heat\_bps 820, cool\_s 3.8 s. Role: lowest cost and fastest cooldown, paired with extreme waste-heat bleed (820 bps) feeding Zone 0/7B instability and social stigma flags.  
Faucet-Sink Closure and Anti-Dominance Check:  
\- No single school minimizes cost\_bps, heat\_bps, and cool\_s simultaneously (verified pairwise across all 12 ordered pairs in Python, exit code 0).  
\- Faucet: Low-cost rapid casting via OUTLAW\_SHUNT or CIVIC\_WARD.  
\- Sink: Mandatory waste-heat accumulation feeding thermal ceiling throttle (9,500 bps) plus social/institutional stigma costs when OUTLAW\_SHUNT is observed outside dead-zone ruins.  
Defunct Relay Sanctuary Mechanics:  
\- Sanctuary Radius: 12.0 m nominal around an intact pre-incident relay pylon.  
\- Waste-Heat Damping Factor: 0.60x (-40 percent heat bleed inside sanctuary radius; e.g., OUTLAW\_SHUNT drops from 820 bps to 492 bps, while remaining above civic baselines to preserve risk tradeoff).  
\- Fail-Forward Fallback: If a sanctuary relay pylon is cracked or depleted, damping reverts cleanly to 1.00x baseline with zero negative heat exploits or hard-locked progression.  
Executable Python Proof (exit code 0, 2026-12-26):  
\- Pairwise Pareto anti-dominance check across all 4 schools: PASS (0 dominated pairs).  
\- sanctuary\_heat(820, True) \== 492 and sanctuary\_heat(220, False) \== 220: PASS.  
End of Section 15\.

## **16\. Section 16 (LANE-B v8.13, Snapshot 151-35b): Systems Iterative Pass 2 Pack (DT-PROG-04-P2, DT-DISC-L02-P2)**

Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist; awaiting :25/:55 Independent Verifier ed3eeba3). Pre-code only; zero runtime LLM; zero art, audio, or production code.

### **16.1 DT-PROG-04-P2 (P2, Iterative Pass 2): Salvage-to-Rune Progression Economy and Anti-Inflation Sink Proof**

Units: Scrip-Clip equivalents per operating hour (SC/hr), synced to DT-WLD-GEO-01 (1.2 kg clean copper wire \= 1 SC nominal).  
Tier Faucet-Sink Table (Owner determination; hardcore\_mult \= 0.85x faucet):  
\- T1: faucet=10.0, repair\_sink=6.0, rune\_wear\_sink=3.0, total\_sink=9.0 (ratio=90.00 percent), net\_nom=+1.00, net\_hc=-0.50, emergency\_floor=2.0 SC.  
\- T2: faucet=22.0, repair\_sink=14.0, rune\_wear\_sink=6.5, total\_sink=20.5 (ratio=93.18 percent), net\_nom=+1.50, net\_hc=-1.80, emergency\_floor=4.0 SC.  
\- T3: faucet=40.0, repair\_sink=26.0, rune\_wear\_sink=12.0, total\_sink=38.0 (ratio=95.00 percent), net\_nom=+2.00, net\_hc=-4.00, emergency\_floor=6.0 SC.  
\- T4: faucet=64.0, repair\_sink=44.0, rune\_wear\_sink=20.0, total\_sink=64.0 (ratio=100.00 percent), net\_nom=+0.00, net\_hc=-9.60, emergency\_floor=8.0 SC.  
Fail-Forward Recovery and Anti-Inflation Bounds:  
\- Anti-inflation invariant: sink\_ratio in \[0.80, 1.00\] across all 4 tiers (prevents late-game currency runaway).  
\- Zero soft-lock invariant: net\_nom \>= 0.0 and emergency salvage stipend floor \>= 2.0 SC/hr at every tier (hardcore negative net requires active salvage efficiency or sanctuary rest).  
\- Executable Python Proof (exit code 0, 2026-12-26): PASS across all 4 tiers.  
\- Proposed Pass 3 next\_pass\_scope: Model Red-Ford March tariff shocks (+20 percent surcharge from DT-WLD-CAST-01-P2 Triangle T1) against T2/T3 salvage-to-repair margins across TOWN-02 and TOWN-04.

### **16.2 DT-DISC-L02-P2 (P2, Iterative Pass 2): Hardcore Thermal-Budget Coupling and Relay Sanctuary Recovery Bounds**

Couples DT-WLD-MAGIC-01 cultural rune schools (Section 15.2) to DT-SEAM-S4-01 thermal ceiling throttle (CEIL\_BPS=9,500, passive COOL\_BPS=300 bps/macro-tick, sanctuary damping=0.60x, hardcore\_mult=1.25x).  
Per-School Hardcore Peak Load Matrix (all values in bps\_per\_macro\_tick):  
\- CIVIC\_WARD: base=300, hc\_1.25x=375 (net\_open=+75), hc\_sanc\_0.60x=225 (net\_sanc=-75).  
\- SCRIBAL\_BIND: base=220, hc\_1.25x=275 (net\_open=-25), hc\_sanc\_0.60x=165 (net\_sanc=-135).  
\- HEARTH\_MEND: base=280, hc\_1.25x=350 (net\_open=+50), hc\_sanc\_0.60x=210 (net\_sanc=-90).  
\- OUTLAW\_SHUNT: base=820, hc\_1.25x=1025 (net\_open=+725), hc\_sanc\_0.60x=615 (net\_sanc=+315).  
Fail-Forward Recovery and Invariants:  
\- Every school remains strictly below CEIL\_BPS (9,500) on single cast at hardcore 1.25x peak load, and sanctuary damping strictly reduces heat bleed (hc\_sanc \< hc\_1.25x) for all 4 schools.  
\- Even OUTLAW\_SHUNT retains positive net heat inside sanctuaries (+315 bps/tick), preserving its outlawed-art risk profile while CIVIC\_WARD, SCRIBAL\_BIND, and HEARTH\_MEND achieve net cooling inside relay sanctuaries.  
\- Executable Python Proof (exit code 0, 2026-12-26): PASS across all 4 schools.  
\- Parity Fix (Snapshot 152-35c, S152-25 reopen): Aligned CIVIC\_WARD base heat\_bps to 300 matching authoritative Section 15.2 (DT-WLD-MAGIC-01); Python recomputed hc\_1.25x=375 (net\_open=+75), hc\_sanc\_0.60x=225 (net\_sanc=-75), exit code 0\.  
\- Proposed Pass 3 next\_pass\_scope: Couple ambient Zone 6M geothermal/winter modifiers from DT-WLD-CYCLE-01-P2 directly to COOL\_BPS (seasonal cool band 240 to 390 bps/tick) and verify sanctuary pylon depletion fallback.  
End of Section 16\.

## **17\. Section 17 (LANE-B v8.14, Snapshot 153-35): DT-PROG-04-P3 Red-Ford March Tariff Shock Analysis**

Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist 5fb03415; dod\_checked=true; awaiting :25/:55 Independent Verifier ed3eeba3). Owner determination on tariff pass-through and smuggling interception bounds. Pre-code only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01).

### **17.1 Tariff Shock Parameters (Synced to DT-WLD-CAST-01-P2 Triangle T1 and Sec 16.1)**

\- Units: Scrip-Clip equivalents per operating hour (SC/hr), synced to DT-WLD-GEO-01 (1.2 kg clean copper wire \= 1 SC nominal).  
\- TOWN-02 (Weir-Guild Hub): \+10 percent indirect pass-through surcharge on repair parts only (rune ink tariff-exempt).  
\- TOWN-04 (Red-Ford March Gate): \+20 percent direct surcharge on both repair parts and imported rune ink.  
\- Hardcore multiplier: 0.85x salvage faucet (matching Sec 16.1).  
\- Anti-dominance smuggling bypass test: 0 percent tariff with 25 percent interception probability and fine \= 1.50x base repair sink (smug\_EV \= 0.375 \* base\_repair).

### **17.2 Per-Tier Tariff Margin Matrix (SC/hr)**

\- T1 (faucet=10.0, floor=2.0): TOWN-02 sink=9.60 (nom=+0.40, hc=-1.10); TOWN-04 sink=10.80 (nom=-0.80, hc=-2.30); BE\_nom=1.080x, BE\_hc=1.271x; legal\_extra=1.80 vs smug\_EV=2.25 SC/hr.  
\- T2 (faucet=22.0, floor=4.0): TOWN-02 sink=21.90 (nom=+0.10, hc=-3.20); TOWN-04 sink=24.60 (nom=-2.60, hc=-5.90); BE\_nom=1.118x, BE\_hc=1.316x; legal\_extra=4.10 vs smug\_EV=5.25 SC/hr.  
\- T3 (faucet=40.0, floor=6.0): TOWN-02 sink=40.60 (nom=-0.60, hc=-6.60); TOWN-04 sink=45.60 (nom=-5.60, hc=-11.60); BE\_nom=1.140x, BE\_hc=1.341x; legal\_extra=7.60 vs smug\_EV=9.75 SC/hr.  
\- T4 (faucet=64.0, floor=8.0): TOWN-02 sink=68.40 (nom=-4.40, hc=-14.00); TOWN-04 sink=76.80 (nom=-12.80, hc=-22.40); BE\_nom=1.200x, BE\_hc=1.412x; legal\_extra=12.80 vs smug\_EV=16.50 SC/hr.

### **17.3 Invariants and Executable Python Verification (exit code 0, 2026-12-26, Snapshot 153-35)**

\- Anti-dominance PASS: smug\_EV strictly exceeds legal\_extra across all 4 tiers (T1..T4), so smuggling bypass is never a risk-free strictly dominant exploit.  
\- Fail-forward zero soft-lock PASS: emergency salvage stipend floor remains \>= 2.0 SC/hr across all 4 tiers (T1 2.0, T2 4.0, T3 6.0, T4 8.0 SC).  
\- Strategic divergence verified: TOWN-02 holds T1 (+0.40) and T2 (+0.10) nominal-positive while TOWN-04 shifts T2 (-2.60) and T3 (-5.60) negative, requiring efficiency upgrades, sanctuary rest, or cross-town arbitrage.  
\- Proposed Pass 4 next\_pass\_scope: Model player diplomacy relief (DT-WLD-CAST-01-P2 Triangle T1 mediation) reverting TOWN-04 tariffs from \+20 percent to \+5 percent while verifying TOWN-02 vs TOWN-04 arbitrage spread caps with DT-WLD-GEO-01-P2.  
End of Section 17\.

## **18\. Section 18 (LANE-B v8.15, Snapshot 154-35): DT-BMK-07 (P2, Bounded): Low-Bandwidth Hex/Pulse Handshake Puzzle**

Status: implemented-unverified  
DoD Checked: true (item 5 Python invariant proof tagged UNVERIFIED\_TOOL\_BLOCKED; execute\_bash policy-blocked in sandbox)  
Scope: Pre-code design specification only. Zero production code, zero visual or audio assets, zero runtime LLM API calls.  
External Precedent: \[Owner Determination\] (inspired by The Martian narrow-channel hex/ASCII contact pacing before fluent communication).

### **18.1 Puzzle Premise and Act Boundary Parity**

A deterministic narrow-channel handshake puzzle hosted on the Zone 3 inert precursor beacon (Act 1 hardware-only contact) and reused at the early Act 2 fringe relay node (first sapient contact when act\_2\_boundary\_crossed \== true).  
\- Act 1 (act\_2\_boundary\_crossed \== false, Zone 3 Beacon): Strictly non-sapient automated calibration transponder. Emits repeatable 2-symbol pulse pairs (LOW=0, HIGH=1) and 4-bit hex nibbles (0x0 to 0xF) with zero dialogue, zero intent inference, and zero alien mind presence.  
\- Act 2 (act\_2\_boundary\_crossed \== true, Fringe Relay): Reuses the exact same 4-stage packet grammar before unlocking fluent dialogue or full Rune VM parsing.

### **18.2 Canonical Narrow-Channel Encoding and Constants**

All packet exchanges operate strictly over canonical LANE-B constants (1 MU \= 1.0 J, 10 ms base tick / 100 Hz, G\_max \= 256 ops/tick).  
\- Symbol alphabet: 2-symbol physical pulse (P0 \= short 100 ms / 10 ticks, P1 \= long 200 ms / 20 ticks), grouped into 4-bit hex nibbles (0x0 to 0xF, 1 nibble \= 4 pulses).  
\- Frame size: Fixed 16-bit packet (4 hex nibbles: Header, PayloadHigh, PayloadLow, XOR\_Checksum).  
\- Transport channel binding:  
  \- Ch B (50 kbps Electric RF, 160.0 s/MB, 0.22222 Wh/MB): Baseline handshake carrier in Zone 3\. Single 16-bit frame plus guard window \= 0.0005 s wire time, throttled to 1 frame per 50 ticks (0.50 s) for deterministic player readability.  
  \- Ch C (2 Mbps Mana Relay, 4.0 s/MB, 0.02500 Wh/MB, QUARANTINE\_MANA\_RELAY): Optional Act 2 higher-rate channel once quarantine clears; packet grammar remains identical during initial handshake.  
\- Out-of-band control mapping: Reuses existing 10-code relay\_ctrl\_code enum without adding duplicate codes.  
\- Validation rule: Reuses batch\_validate (3 to 4 clues required per transition) and PROVISIONAL vs CONFIRMED state lock.

### **18.3 Four-Stage Deterministic Handshake Sequence**

The player (operating Prime Body console) must complete four ordered stages to promote handshake\_state from PROVISIONAL to CONFIRMED:  
\- Stage 1 (SYNC): Beacon transmits preamble 0xA5A5 (1010 0101 1010 0101). Player echoes 0x5A5A (bitwise complement) with valid 4-bit XOR checksum. Energy cost: 10 MU (10.0 J). On success, stage advances to PROBE\_UNIT.  
\- Stage 2 (PROBE\_UNIT): Beacon emits 3 calibration pulses corresponding to a known physical reference from Zone 3 field readings (base tick count, mass ratio, or frequency band). Player returns matching 2-nibble scalar \+ header nibble. Energy cost: 25 MU (25.0 J).  
\- Stage 3 (ACK\_CKSUM): Beacon sends a 3-clue verification burst (batch\_validate minimum 3 clues). Player must transmit XOR checksum nibble across all three PayloadHigh/PayloadLow bytes. Energy cost: 40 MU (40.0 J).  
\- Stage 4 (OPEN\_GRAMMAR): Beacon replies with confirmation frame 0xF00F. Player sends final ACK frame 0x0FF0. Energy cost: 25 MU (25.0 J). Total clean-run handshake cost: 100 MU (100.0 J \= 0.02778 Wh equivalent).

### **18.4 Mismatch States, Costs, Lockouts, and Fail-Forward Recovery**

All errors map deterministically onto canonical comms\_mismatch\_state values with zero soft-locks:  
\- ALIGNED: Valid frame and checksum; consumes only stage MU cost (total 100 MU clean run).  
\- SYNTAX\_ONLY\_ECHO (well-formed 16-bit frame with wrong payload nibble or bad complement): Consumes canonical 150 MU penalty (150.0 J \= 0.04167 Wh), emits diagnostic pulse mismatch count (0 to 4 nibbles matched), and resets only the current stage (never wipes prior confirmed stages).  
\- DISCREPANT\_NO\_REFERENT (invalid checksum twice consecutively or forged header outside 0x0 to 0xF table): Consumes canonical 350 MU penalty (350.0 J \= 0.09722 Wh) and triggers canonical 12 hr lockout timer on that beacon node (4,320,000 ticks at 10 ms).  
\- Fail-forward recovery:  
  \- Lockout expiry automatically restores the beacon to Stage 1 (or last CONFIRMED stage) with a deterministic hint table cached in P1 log (3 progressive clues unlocked after 1 failed cycle).  
  \- If Prime Body lacks sufficient MU or pack energy to retry, player may return to Pod dock, recharge, or wait out the 12 hr timer; no irreversible bricking or destroyed beacon state exists.

### **18.5 Bounds, Extreme Cases, and Degraded/Hardcore Modes**

\- Zero MU / zero pack energy: Handshake transmit button disables cleanly; zero partial frame corruption, beacon stays at last CONFIRMED stage.  
\- Peak load (G\_max \= 256 ops/tick): Handshake parser consumes \<= 12 ops/tick peak (\< 5% of tick budget).  
\- Thermal / extreme cold (-40 C pack cap 253.80 Wh): Even a worst-case double DISCREPANT\_NO\_REFERENT sequence (700 MU \= 0.19444 Wh) represents \< 0.08% of cold-derated pack capacity, ensuring puzzle errors never unexpectedly kill the player while still enforcing real 12 hr tactical pacing cost.  
\- Degraded / Hardcore mode: Disables nibble-match count echo on SYNTAX\_ONLY\_ECHO; player relies solely on raw 2-symbol pulse waveform parity and XOR check.

### **18.6 Faucet-Sink Closure, Anti-Dominance, and Cross-Lane Alignment**

\- Faucet-sink closure: Puzzle consumes MU (100 MU clean, 150 MU echo penalty, 350 MU discrepant penalty) and time (0.50 s/frame or 12 hr lockout). Grants zero consumable resources or free energy; reward is strictly protocol state unlock (OPEN\_GRAMMAR).  
\- Anti-dominance check: Brute-forcing 16-bit frames is bounded by the 2-strike DISCREPANT\_NO\_REFERENT 12 hr lockout and 350 MU penalty, making clue-reading strictly dominant over blind guessing while remaining recoverable on failure.  
\- Cross-lane alignment: Uses canonical LANE-B Ch B / Ch C rates, relay\_ctrl\_code enum, batch\_validate, PROVISIONAL/CONFIRMED, and comms\_mismatch\_state with zero duplicate enums. Act 1 Zone 3 beacon preserves zero-sapient rule.  
\- Python invariant proof: UNVERIFIED\_TOOL\_BLOCKED (execute\_bash policy-blocked in sandbox).  
End of Section 18\.

## **19\. Section 19 (LANE-B v8.16, Snapshot 156-05): DT-PROG-04-P4 Diplomacy Tariff Relief, Arbitrage Spread Caps, and Locked Owner Rulings Parity**

Status: implemented-unverified (producer=:05/:35 Systems and Constants Specialist; dod\_checked=true; awaiting :25/:55 Independent Verifier ed3eeba3). Owner determination on diplomacy relief rates and arbitrage fee floors. Pre-code only; zero runtime LLM; visuals/audio out of scope (G-SCOPE-01).

### **19.1 Triangle T1 Diplomacy Relief Parameters (Synced to Section 16.1 and Section 17\)**

\- Units: Scrip-Clip equivalents per operating hour (SC/hr), synced to DT-WLD-GEO-01 (1.2 kg clean copper wire \= 1 SC nominal).  
\- TOWN-02 (Weir-Guild Hub, unchanged from Section 17.1): \+10 percent indirect pass-through surcharge on repair parts only (rune ink tariff-exempt).  
\- TOWN-04 (Red-Ford March Gate, relieved via DT-WLD-CAST-01-P2 Triangle T1 mediation): direct surcharge drops from \+20 percent (Section 17.1) to \+5 percent on both repair parts and imported rune ink.  
\- Hardcore multiplier: 0.85x salvage faucet (matching Section 16.1 and Section 17.1).  
\- Round-trip convoy/escort arbitrage fee floor: 1.50 SC/hr base transport cost between TOWN-02 and TOWN-04.

### **19.2 Per-Tier Relieved Margin and Arbitrage Spread Matrix (SC/hr)**

Computed directly against Section 16.1 base faucet/sink values (T1 repair 6.0 / rune 3.0; T2 repair 14.0 / rune 6.5; T3 repair 26.0 / rune 12.0; T4 repair 44.0 / rune 20.0):  
\- T1 (faucet=10.0, hc\_faucet=8.5, floor=2.0):  
  \- TOWN-04 (+5% both): repair=6.30, rune=3.15, sink=9.45 (nom=+0.55, hc=-0.95); BE\_nom=0.945x, BE\_hc=1.112x.  
  \- TOWN-02 (+10% repair only, Sec 17.2): sink=9.60 (nom=+0.40, hc=-1.10).  
  \- Arbitrage spread (TOWN-02 sink minus TOWN-04 sink): 0.15 SC/hr (strictly below 1.50 SC/hr convoy fee floor; net=-1.35 SC/hr).  
\- T2 (faucet=22.0, hc\_faucet=18.7, floor=4.0):  
  \- TOWN-04 (+5% both): repair=14.70, rune=6.825 (6.83), sink=21.525 (21.53) (nom=+0.475 / \+0.48, hc=-2.825 / \-2.83); BE\_nom=0.978x, BE\_hc=1.151x.  
  \- TOWN-02 (+10% repair only, Sec 17.2): sink=21.90 (nom=+0.10, hc=-3.20).  
  \- Arbitrage spread: 0.375 SC/hr (0.38 rounded; strictly below 1.50 SC/hr convoy fee floor; net=-1.125 SC/hr).  
\- T3 (faucet=40.0, hc\_faucet=34.0, floor=6.0):  
  \- TOWN-04 (+5% both): repair=27.30, rune=12.60, sink=39.90 (nom=+0.10, hc=-5.90); BE\_nom=0.998x, BE\_hc=1.174x.  
  \- TOWN-02 (+10% repair only, Sec 17.2): sink=40.60 (nom=-0.60, hc=-6.60).  
  \- Arbitrage spread: 0.70 SC/hr (strictly below 1.50 SC/hr convoy fee floor; net=-0.80 SC/hr).  
\- T4 (faucet=64.0, hc\_faucet=54.4, floor=8.0):  
  \- TOWN-04 (+5% both): repair=46.20, rune=21.00, sink=67.20 (nom=-3.20, hc=-12.80); BE\_nom=1.050x, BE\_hc=1.235x.  
  \- TOWN-02 (+10% repair only, Sec 17.2): sink=68.40 (nom=-4.40, hc=-14.00).  
  \- Arbitrage spread: 1.20 SC/hr (strictly below 1.50 SC/hr convoy fee floor; net=-0.30 SC/hr).

### **19.3 Invariants and Next Pass Scope**

\- Anti-Arbitrage Dominance PASS (analytical inline): TOWN-02 minus TOWN-04 spread remains strictly capped below the 1.50 SC/hr round-trip convoy fee floor across all 4 tiers (0.15, 0.375, 0.70, 1.20 SC/hr), so mediation restores strategic TOWN-04 viability without creating an infinite risk-free hauling loop.  
\- Fail-Forward Zero Soft-Lock PASS: Emergency salvage stipend floor stays \>= 2.0 SC/hr across T1 to T4 (T1 2.0, T2 4.0, T3 6.0, T4 8.0 SC).  
\- Strategic Outcome: Diplomacy relief flips TOWN-04 nominal margins positive at T1 (+0.55), T2 (+0.48), and T3 (+0.10) vs Section 17.2 shock losses (-0.80, \-2.60, \-5.60).  
\- Proposed Pass 5 next\_pass\_scope: Model diplomatic relapse / border friction resetting TOWN-04 tariffs partway (+12.5 percent) under hostile faction drift, testing hysteresis and town-ledger stability.  
\- Python invariant proof: UNVERIFIED\_TOOL\_BLOCKED (execute\_bash policy-blocked in sandbox).

### **19.4 Locked Owner Rulings Parity Alignment (2026-12-26)**

Supersedes earlier flagged drift lines without deleting historical sections (aligned with 06\_Core\_Playability\_Packet Locked Owner Rulings, 2026-12-26):  
1\. Player Body Morphology (Superseded prior wording in Section 11.1 VERB\_MOVE\_WALK and Section 14.27.1; see `docs/decisions/ADR-002-protagonist-body.md`): The player's Prime Body is HUMANOID with two articulated arms (`TIER_0_PRIME_HUMANOID`; armored knight silhouette in Act 2+). Auxiliary four-legged chassis exist strictly as separate auxiliary bots or drones, never the player's own body. Transport/mass constants remain unchanged pending independent verifier recalibration.  
2\. Minute-Zero Mana Immunity (Supersedes Section 3.1 Faraday-first immunity framing for minute zero): Option 3 governs the player's starting state. The player starts mana-inert (zero internal mana equals zero curse, soul-magic, mana-drain, or mana-sense latching). Physical spell outputs (heat, kinetic force, light, electric arcs) continue to obey normal physics. Faraday shielding (\>85 dB HF E-field) and spell-resistant armor are later earned upgrades.  
3\. Mana Pack / Compute Tradeoff: Remaining pure electric keeps the chassis mana-inert and invisible to mana-sense. Mounting mana energy packs or hybrid rune compute unlocks extra power/compute headroom but introduces a targetable internal mana surface enabling curse/drain/mana-sense coupling proportional to mounted mana load.  
End of Section 19\.

## **Section 20\. DT-PROG-04-P5: Diplomatic Relapse Tariff Hysteresis and Town-Ledger Stability (v8.17, Snapshot 156-35)**

Status: implemented-unverified (dod\_checked=true; producer-owned, awaiting :25/:55 Independent Verifier). Python/CLI numeric proof tag: UNVERIFIED\_TOOL\_BLOCKED.  
Scope and Parity Rules:  
\- Pre-code specification only (zero production code, zero visual/audio assets, zero runtime LLM).  
\- Act 1 (Zones 0 to 4\) remains strictly zero-sapient; town tariff hysteresis applies exclusively to Act 2+ settlements.  
\- Locked Owner Rulings parity: Player Body is HUMANOID (two articulated arms; quadrupeds auxiliary only); Option 3 mana-inert starting state; mounted mana-pack/hybrid rune compute introduces a targetable internal mana surface with reversible 2-tick contactor fallback.

### **20.1 Base Faucet/Sink and Settlement Baseline Parity**

From Section 16.1 (SC/hr, hc\_mult \= 0.85) and Section 17.2 / Section 19.2:  
\- T1: nominal faucet 10.0, hc faucet 8.50, repair base 6.0, rune base 3.0 (combined base 9.0), floor 2.0.  
\- T2: nominal faucet 22.0, hc faucet 18.70, repair base 14.0, rune base 6.5 (combined base 20.5), floor 4.0.  
\- T3: nominal faucet 40.0, hc faucet 34.00, repair base 26.0, rune base 12.0 (combined base 38.0), floor 6.0.  
\- T4: nominal faucet 64.0, hc faucet 54.40, repair base 44.0, rune base 20.0 (combined base 64.0), floor 8.0.  
\- TOWN-02 (+10% repair only): sinks T1 9.60, T2 21.90, T3 40.60, T4 68.40 SC/hr.  
\- TOWN-04 relieved (+5% both repair and rune): sinks T1 9.45, T2 21.525, T3 39.90, T4 67.20 SC/hr.  
\- Round-trip convoy arbitrage fee floor: 1.50 SC/hr.

### **20.2 Diplomatic Relapse Tariff (+12.5% Both Sinks) and Exact Arithmetic**

Under hostile faction drift, TOWN-04 resets partway from \+5% relieved to \+12.5% (multiplier 1.125) on both repair parts and rune ink:  
\- T1 relapse sink: 9.0 \* 1.125 \= 10.125 SC/hr. Nominal net \-0.125 SC/hr; hc net \-1.625 SC/hr.  
\- T2 relapse sink: 20.5 \* 1.125 \= 23.0625 SC/hr. Nominal net \-1.0625 SC/hr; hc net \-4.3625 SC/hr.  
\- T3 relapse sink: 38.0 \* 1.125 \= 42.75 SC/hr. Nominal net \-2.75 SC/hr; hc net \-8.75 SC/hr.  
\- T4 relapse sink: 64.0 \* 1.125 \= 72.00 SC/hr. Nominal net \-8.00 SC/hr; hc net \-17.60 SC/hr.

### **20.3 Arbitrage Spreads vs. TOWN-02 and Convoy Fee Floor (1.50 SC/hr)**

Spread \= TOWN-04 relapse sink minus TOWN-02 sink:  
\- T1 spread: 10.125 \- 9.60 \= 0.525 SC/hr (net after 1.50 fee: \-0.975 SC/hr, unprofitable).  
\- T2 spread: 23.0625 \- 21.90 \= 1.1625 SC/hr (net after 1.50 fee: \-0.3375 SC/hr, unprofitable).  
\- T3 spread: 42.75 \- 40.60 \= 2.15 SC/hr (net after 1.50 fee: \+0.65 SC/hr, profitable).  
\- T4 spread: 72.00 \- 68.40 \= 3.60 SC/hr (net after 1.50 fee: \+2.10 SC/hr, profitable).  
Result: diplomatic relapse keeps low-tier (T1, T2) local supply friction intact without spawning trivial early-game convoy loops, while opening purposeful high-tier (T3, T4) cross-town supply arbitrage.

### **20.4 Hysteresis Deadband and Anti-Flapping Rule**

\- Enter relapse (+5% \-\> \+12.5%): faction hostility \>= 65 sustained for 2 consecutive macro ticks.  
\- Exit relapse (+12.5% \-\> \+5%): faction hostility \<= 50 (15-point deadband) sustained for 3 consecutive macro ticks.  
\- Minimum hold: edict\_cooldown\_ticks \>= 3 macro ticks (18.0 hr) between any tariff transitions.  
\- Ledger invariant:TOWN-04 floor payouts (2.0 / 4.0 / 6.0 / 8.0 SC/hr) remain exempt from relapse surcharges.

### **20.5 Next Pass Scope**

\- Next pass (DT-PROG-04-P6): dual-front shock combining TOWN-04 \+12.5% diplomatic relapse with TOWN-02 \+15% copper-tax escalation.  
End of Section 20\.

## **Section 21\. DT-PROG-04-P6: Dual-Front Tariff Shock, Branch C Cap, and Cross-Lane Outbreak/Queue Coupling (v8.18, Snapshot 159-35)**

Status: implemented-unverified (dod\_checked=true; producer=:05/:35 Systems and Constants Specialist; awaiting :25/:55 Independent Verifier ed3eeba3). Python/CLI numeric proof tag: UNVERIFIED\_TOOL\_BLOCKED (execute\_bash policy-blocked in sandbox).  
Scope and Parity Rules:  
\- Pre-code specification only (zero production code, zero visual/audio assets, zero runtime LLM).  
\- Act 1 (Zones 0 to 4\) remains strictly zero-sapient; tariff shocks apply exclusively to Act 2+ settlements.  
\- Locked Owner Rulings parity: Player Body is HUMANOID (two articulated arms; quadrupeds auxiliary only); Option 3 mana-inert starting state; mounted mana-pack/hybrid rune compute introduces a targetable internal mana surface with reversible 2-tick contactor fallback.

### **21.1 Dual-Front Shock Parameters (Synced to Sections 16.1, 17.2, 19.2, and 20.2)**

\- Units: Scrip-Clip equivalents per operating hour (SC/hr), synced to DT-WLD-GEO-01 (1.2 kg clean copper wire \= 1 SC nominal).  
\- TOWN-02 (Weir-Guild Hub): escalates from \+10% (Sec 17.1) to \+15% copper-tax surcharge on repair parts only (rune ink remains tariff-exempt). Formula: sink\_T02\_esc \= (1.15 \* repair\_base) \+ rune\_base.  
\- TOWN-04 (Red-Ford March Gate): remains in \+12.5% diplomatic relapse (Sec 20.2) on both repair parts and rune ink. Formula: sink\_T04\_rel \= 1.125 \* (repair\_base \+ rune\_base).  
\- Double-Branch-C Stacked Cap (aligned to DT-WLD-KNOW-01-P4 and DT-WLD-GEO-01-P2): regional and diplomatic surcharges combined never exceed \+32.5% (1.325x combined base).  
\- Hardcore multiplier: 0.85x salvage faucet (Sec 16.1).  
\- Round-trip convoy arbitrage fee floor: 1.50 SC/hr.

### **21.2 Per-Tier Dual-Front Margin and Arbitrage Matrix (SC/hr)**

\- T1 (faucet 10.0, hc 8.50, repair 6.0, rune 3.0, base 9.0, floor 2.0):  
  \- TOWN-02 (+15% repair only): sink 9.90 SC/hr (nom \+0.10, hc \-1.40).  
  \- TOWN-04 (+12.5% both): sink 10.125 SC/hr (nom \-0.125, hc \-1.625).  
  \- Spread (TOWN-04 minus TOWN-02): 0.225 SC/hr (net after 1.50 fee: \-1.275 SC/hr, unprofitable).  
  \- Branch C cap (+32.5%): 11.925 SC/hr (nom \-1.925, hc \-3.425).  
\- T2 (faucet 22.0, hc 18.70, repair 14.0, rune 6.5, base 20.5, floor 4.0):  
  \- TOWN-02 (+15% repair only): sink 22.60 SC/hr (nom \-0.60, hc \-3.90).  
  \- TOWN-04 (+12.5% both): sink 23.0625 SC/hr (nom \-1.0625, hc \-4.3625).  
  \- Spread (TOWN-04 minus TOWN-02): 0.4625 SC/hr (net after 1.50 fee: \-1.0375 SC/hr, unprofitable).  
  \- Branch C cap (+32.5%): 27.1625 SC/hr (nom \-5.1625, hc \-8.4625).  
\- T3 (faucet 40.0, hc 34.00, repair 26.0, rune 12.0, base 38.0, floor 6.0):  
  \- TOWN-02 (+15% repair only): sink 41.90 SC/hr (nom \-1.90, hc \-7.90).  
  \- TOWN-04 (+12.5% both): sink 42.75 SC/hr (nom \-2.75, hc \-8.75).  
  \- Spread (TOWN-04 minus TOWN-02): 0.85 SC/hr (net after 1.50 fee: \-0.65 SC/hr, unprofitable).  
  \- Branch C cap (+32.5%): 50.35 SC/hr (nom \-10.35, hc \-16.35).  
\- T4 (faucet 64.0, hc 54.40, repair 44.0, rune 20.0, base 64.0, floor 8.0):  
  \- TOWN-02 (+15% repair only): sink 70.60 SC/hr (nom \-6.40, hc \-16.00).  
  \- TOWN-04 (+12.5% both): sink 72.00 SC/hr (nom \-8.00, hc \-17.60).  
  \- Spread (TOWN-04 minus TOWN-02): 1.40 SC/hr (net after 1.50 fee: \-0.10 SC/hr, unprofitable).  
  \- Branch C cap (+32.5%): 84.80 SC/hr (nom \-20.80, hc \-30.40).  
Analytical Finding: Dual-front escalation collapses all four tiers (T1 to T4) below the 1.50 SC/hr convoy fee floor (even T4 flips from \+2.10 SC/hr in Sec 20.3 to \-0.10 SC/hr), shutting down trivial inter-town arbitrage while pushing players toward diplomacy, guild efficiency, or local preventive maintenance.

### **21.3 Cross-Lane Coupling: Smuggling Queue Saturation and Ecology Surges**

\- LANE-C Sec 21 Coupling: When dual-front tariffs compress legal spreads below 1.50 SC/hr, smuggling bypass incentives rise, adding up to \+180 bps/d per corridor (cap \+360 bps/d) to unrest\_bps and feeding FIFO warrant\_dispatch\_queue (max\_active\_warrants \= 32, overflow\_backlog\_count max 64, 2 d mounted / 4 d unmounted lag). Anti-dominance holds because smug\_EV (0.375 \* base\_repair) continues to exceed legal surcharges on all tiers.  
\- LANE-G Sec 36/37 Coupling: Under simultaneous pest outbreak and drought surges, combined maintenance cost multiplier remains capped at 2.1375x (strictly below the 3.00x Section 12.2 hard ceiling).  
\- Anti-Flapping and Soft-Lock Floor: Tariff hysteresis requires hostility \<= 50 for 3 consecutive macro ticks and edict\_cooldown\_ticks \>= 3 (18.0 hr) to exit relapse. Emergency salvage stipend floors (2.0 / 4.0 / 6.0 / 8.0 SC/hr) remain strictly exempt from both \+15% copper-tax and \+32.5% Branch C caps.

### **21.4 Next Pass Scope**

\- Next pass (DT-PROG-04-P7): model copper-tax rollback (+15% to \+10%) coupled with Tier 2 preventive rebuild financing from LANE-G Sec 37/38.  
\- Python invariant proof: UNVERIFIED\_TOOL\_BLOCKED (execute\_bash policy-blocked in sandbox).  
End of Section 21\.

## **Section 22\. DT-PROG-04-P7 (v8.19): Copper-Tax Rollback (+15% to \+10%) Coupled with Tier 2 Preventive Rebuild Financing**

Status: implemented-unverified  
Pass: Pass 7 (iterative, P2, Systems Producer Snapshot 159-35c, 2026-12-26)  
Verification tag: UNVERIFIED\_TOOL\_BLOCKED (execute\_bash policy-blocked; analytical bounds derived directly from canonical LANE-B Section 21 and LANE-G Sections 37 and 38 constants)  
Scope guard: Pre-code specification only (G-SCOPE-01); zero visuals, audio, or production code; zero runtime LLM; Act 1 (act\_2\_boundary\_crossed \== false, Zones 0 to 4\) remains strictly zero-sapient; 2026-12-26 Locked Owner Rulings remain active (HUMANOID two-arm player body, Option 3 mana-inert start, hybrid compute and mana-pack tradeoff with reversible 2-tick contactor fallback).

### **22.1 Rollback Delta and Convoy Spread Restoration**

Rolling back the TOWN-02 copper-tax escalation from \+15% to \+10% (applied to repair only; rune cost unchanged) restores the following per-tier sink totals (in SC/hr, alongside canonical faucets with hc\_mult \= 0.85, TOWN-04 \+12.5% diplomatic relapse applied to both repair and rune, and Branch C \+32.5% hard ceiling):  
\- T1: Faucet 10.0 SC/hr (hc 8.50); Repair 6.0; Rune 3.0; Base total 9.0; Floor 2.0. TOWN-02 at \+15% \= 9.90 SC/hr. TOWN-02 at \+10% \= 9.60 SC/hr (rollback savings \= 0.30 SC/hr). TOWN-04 at \+12.5% \= 10.125 SC/hr. Spread (TOWN-04 minus TOWN-02) rises from 0.225 SC/hr (+15%) to 0.525 SC/hr (+10%), still below the 1.50 SC/hr convoy floor. Branch C ceiling \= 11.925 SC/hr.  
\- T2: Faucet 22.0 SC/hr (hc 18.70); Repair 14.0; Rune 6.5; Base total 20.5; Floor 4.0. TOWN-02 at \+15% \= 22.60 SC/hr. TOWN-02 at \+10% \= 21.90 SC/hr (rollback savings \= 0.70 SC/hr). TOWN-04 at \+12.5% \= 23.0625 SC/hr. Spread rises from 0.4625 SC/hr to 1.1625 SC/hr, still below the 1.50 SC/hr convoy floor. Branch C ceiling \= 27.1625 SC/hr.  
\- T3: Faucet 40.0 SC/hr (hc 34.00); Repair 26.0; Rune 12.0; Base total 38.0; Floor 6.0. TOWN-02 at \+15% \= 41.90 SC/hr. TOWN-02 at \+10% \= 40.60 SC/hr (rollback savings \= 1.30 SC/hr). TOWN-04 at \+12.5% \= 42.75 SC/hr. Spread rises from 0.85 SC/hr to 2.15 SC/hr (+0.65 SC/hr net margin above the 1.50 SC/hr convoy floor). Branch C ceiling \= 50.35 SC/hr.  
\- T4: Faucet 64.0 SC/hr (hc 54.40); Repair 44.0; Rune 20.0; Base total 64.0; Floor 8.0. TOWN-02 at \+15% \= 70.60 SC/hr. TOWN-02 at \+10% \= 68.40 SC/hr (rollback savings \= 2.20 SC/hr). TOWN-04 at \+12.5% \= 72.00 SC/hr. Spread rises from 1.40 SC/hr to 3.60 SC/hr (+2.10 SC/hr net margin above the 1.50 SC/hr convoy floor). Branch C ceiling \= 84.80 SC/hr.

### **22.2 Tier 2 Preventive Rebuild Financing Equivalence**

From LANE-G Sections 37 and 38, one Tier 2 preventive rebuild requires 180.0 Wh energy plus 8.0 kg clean copper. At the canonical coinage conversion (1.2 kg clean copper \= 1 SC, 1 SC \= 12 BM \= 144 CT), 8.0 kg copper equals exactly 20/3 SC \= 6.6667 SC \= 6 SC 8 BM (80 BM \= 960 CT).  
Payback duration using rollback savings alone (TOWN-02 \+15% to \+10% delta, ignoring extra convoy margin):  
\- T1 (0.30 SC/hr savings): 22.22 hr (23 whole hours; exceeds one 18.0 hr edict cooldown, requires two macro-tick windows or Relief Band C \-50% tithe \+ 2.0 SC/hr stipend floor).  
\- T2 (0.70 SC/hr savings): 9.52 hr (10 whole hours; fully financed inside one 18.0 hr edict\_cooldown\_ticks \>= 3 window with 8.48 hr remaining).  
\- T3 (1.30 SC/hr savings): 5.13 hr (6 whole hours; fully financed inside one 18.0 hr window with 12.87 hr remaining).  
\- T4 (2.20 SC/hr savings): 3.03 hr (4 whole hours; fully financed inside one 18.0 hr window with 14.97 hr remaining).

### **22.3 Cooldown, Relapse Exit, and Profile 3 Trigger Alignment**

Under LANE-G Section 38 Profile 3 (5-year mega-drought over 4,800 ticks / 10 yr), Tier 2 triggers occur at Yr 4.21 (silt, tick 2,021) and Yr 5.00 (salinity, tick 2,400).  
\- Edict cooldown invariant: edict\_cooldown\_ticks \>= 3 (18.0 hr minimum lock).  
\- Diplomatic relapse exit invariant: exiting TOWN-04 \+12.5% relapse requires hostility \<= 50 for 3 consecutive macro ticks (18.0 hr).  
\- Financing lead rule: enacting the \+15% to \+10% copper-tax rollback proactively no later than tick 2,018 (3+ ticks prior to silt Tier 2 trigger) ensures T2, T3, and T4 operations self-fund 1.0x copper rebuild material (6 SC 8 BM) before triggering silt failure, while preserving Relief Band C stipend floors (2.0, 4.0, 6.0, 8.0 SC/hr) and never breaching Branch C \+32.5% ceilings.

### **22.4 Verification Status and Next Pass Scope**

\- Verification status: UNVERIFIED\_TOOL\_BLOCKED (pure analytical verification from locked constants; CLI/Python check deferred until sandbox execution permitted).  
\- next\_pass\_scope (DT-PROG-04-P8, optional after DT-WLD-CYCLE-01-P8): bind TOWN-02 weir-guild repair bond drawdowns and multi-node flush-credit distribution to T1/T2 rollback reserve pools during twin Yr 4.21 and Yr 5.00 bursts.  
End of Section 22\.

## **23\. PROP-PERC-03: Hybrid Compute and Mana-Pack Coupling Gate for model\_shard Swaps (2026-12-27, systems\_05\_35, implemented-unverified)**

Status: implemented-unverified (pre-code cross-check per G-SCOPE-01 and 2026-12-26 Locked Owner Rulings; zero production code or runtime LLM APIs; Python verification scripts UNVERIFIED\_TOOL\_BLOCKED due to policy-denied execute\_bash).

### **23.1 Option 3 Mana-Inert Start and Contactor Gating**

Consistent with the 2026-12-26 Locked Owner Rulings and LANE-A Sec 21:  
\- Pure Electric Mode (Default Start): The HUMANOID two-arm body begins mana-inert with internal\_mana\_surface \= false. Only pure-electric model\_shard payloads validated within the 3.0 to 6.0 W Shielded COTS ARM/Linux rail (\<= 6000 mW) and \<= 1.5 W rad-hard MCU watchdog envelope may mount.  
\- Hybrid Rune Compute / Mana-Pack Coupling: Mounting mana energy packs or engaging hybrid rune compute hardware transitions the runtime bus flag to internal\_mana\_surface \= true for the duration of coupling. While coupled, specialized hybrid-accelerated adapter shards may be scheduled, exposing the host to Ambient Field Exposure / mana-surface rules specified in LANE-B.  
\- Reversible 2-Tick Contactor Fallback: If a model\_shard swap triggers a watchdog anomaly, bus droop, or unwanted ambient mana coupling, the reversible physical contactor opens in exactly 2 base ticks (20 ms at 10 ms/tick). Opening the contactor restores internal\_mana\_surface \= false, ejects any coupled hybrid shard handle, and falls back deterministically to the last verified pure-electric INT8\_W8A16 or INT4\_DISTILLED baseline shard.

### **23.2 Compatibility Rejection Codes**

\- ERR\_MANA\_SURFACE\_LOCKED: Returned when a shard requires internal\_mana\_surface \= true while the host operates in pure-electric mana-inert mode.  
\- ERR\_CONT\_UNSTABLE: Returned if a shard swap is attempted during an active 2-tick contactor transition window.  
\- ERR\_ZERO\_LLM\_VIOLATION: Static gate rejecting any shard declaring an external network/LLM token-generation dependency. All Tier 0 Pod distillation and Tier 1 adapter swaps remain strictly deterministic and local.

### **23.3 Act 1 Zero-Sapient Scope Preservation**

No model\_shard modality (VISION, AUDIO, MULTIMODAL, FUSION\_HEAD) or Pod distillation job may introduce sapient speech decoding, dialog trees, or sapient entity taxonomy within Act 1 (Zones 0 to 4).

## **Section 24: PROP-SKILL-02 Lossy Pod Compilation Contract (Rune and Perception Boundary)**

Status: implemented-unverified (producer handoff by systems\_05\_35, pending verifier\_25\_55 review)  
Ticket Reference: PROP-SKILL-02 (P1, systems, Cluster B, lanes LANE-B and LANE-H)  
Spec Anchor: [Doc 08](repo-local-reference) and [CANONICAL-CONSTANTS-AND-ZONE-LOCK](repo-local-reference)  
Cross-Reference: [LANE-H-CRAFTING-EXPERIMENTATION-RECIPES](repo-local-reference) Section 7 (PROP-SKILL-01) and Section 8 (PROP-SKILL-02)

### **24.1 Scope and Mana-Safety Compatibility**

Pod compilation converts accumulated raw vector\_shard records into a single Rank-8 W8A16 LoRA compiled\_skill\_pack on Pod Tier 0 compute only. Because the prime chassis is a humanoid two-arm body running Option 3 mana-inert start (internal\_mana\_surface \= false, 3.0 to 6.0 W COTS ARM with \<= 1.5 W rad-hard MCU watchdog, reversible 2-tick / 20 ms contactor fallback), compilation never mutates rune-contact hardware states or enables runtime LLM execution. All compiled packs inherit existing rejection guards (ERR\_MANA\_SURFACE\_LOCKED, ERR\_CONT\_UNSTABLE, ERR\_ZERO\_LLM\_VIOLATION) and Act 1 (Zones 0-4) strictly zero-sapient boundaries.

### **24.2 Shard-to-Pack Compilation Thresholds and Compatibility Lock**

1\. Raw input unit: vector\_shard entry \= 640 B exact (512 B INT8 embedding plus 128 B header, provenance, label, and CRC32).  
2\. Minimum batch threshold (N\_min): 64 entries (40,960 B, 40.00 KB). Batches below N\_min are rejected with ERR\_INSUFFICIENT\_SHARDS to prevent overfit LoRA weights.  
3\. Nominal consolidation target (N\_target): 200 entries (128,000 B, 125.00 KB) for MobileFaceNet ArcFace recognition packs.  
4\. Maximum consolidation batch (N\_max): 1,000 entries (640,000 B, 625.00 KB) per Pod compilation pass for BirdNET+ V3.0 pruned and BioCLIP ViT-B/16 packs. Full sortie pool ceiling remains 10,000 entries (6,400,000 B, 6,250.00 KB, 6.1035 MB) inside the 8,192 KB active\_vector\_shard\_pool.  
5\. Output pack compatibility lock: Every compiled\_skill\_pack carries the exact 64 B header (parent\_backbone\_hash, regression\_delta\_f32, watt\_overhead\_mw\_u32, legibility\_score\_f32, and Zone 7B lock bit). Hot-swap or rune-boundary binding fails closed with ERR\_BACKBONE\_HASH\_MISMATCH if parent\_backbone\_hash does not match the active chassis perception backbone.  
6\. Pack size ceiling: Hard limit \<= 4.0 MB (4,096 KB, 4,194,304 B) per compiled\_skill\_pack slot inside the 8,192 KB compiled\_skill\_pack\_slots partition (max 2 Tier-A slots).  
   a. MobileFaceNet ArcFace: 64 KB (65,536 B) delta plus 64 B header \= 65,600 B total (1.95x compression from 200 shards; 9.76x compression from 1,000 shards).  
   b. BirdNET+ V3.0 pruned: 1,191,168 B delta (1.1360 MiB, 18,612 blocks of 64 B, 0 remainder mod 64; 1.58% of 72 MiB pruned backbone, rounding to 1.6%) plus 64 B header \= 1,191,232 B total (18,613 blocks of 64 B; INTAKE-ADVSYS-6 / F-06 verified in Python).  
   c. BioCLIP ViT-B/16: 2.75 MB delta plus 64 B header \= 2,883,648 B total (1,310,656 B / 1.25 MB headroom below ceiling).

### **24.3 Zone 7B Lockout and Power Budget Guardrails**

1\. Pod Tier 0 compute envelope: 180 W idle / 650 W peak DC (470 W incremental compile delta). Tier A Fast LoRA-Only Consolidation passes (not full distillation; Day 0 380 W throttled / 200 W marginal equivalents in parentheses, 2.35x duration scale): MobileFaceNet ArcFace / Rank-2 Quick Patch 30 s pass \= 5.42 Wh wall, 3.92 Wh incremental (70.5 s / 7.44 Wh wall throttled); BirdNET+ V3.0 pruned / Rank-8 Standard 120 s pass \= 21.67 Wh wall, 15.67 Wh incremental (282.0 s / 29.77 Wh wall throttled); BioCLIP ViT-B/16 / Rank-16 Deep Merge 240 s pass \= 43.33 Wh wall, 31.33 Wh incremental (564.0 s / 59.53 Wh wall throttled). Tier B Full Distillation/Calibration passes (mirrored from LANE-A Section 25.3 and LANE-M Section 25.2; 100 Hz base ticks and Day 0 380 W throttled equivalents in parentheses): CLASS\_S\_LORA\_FINE\_TUNE 6.0 min (36,000 ticks) \= 65.00 Wh wall, 47.00 Wh incremental (14.1 min / 89.30 Wh wall throttled); CLASS\_M\_STUDENT\_DISTILL 24.0 min (144,000 ticks) \= 260.00 Wh wall, 188.00 Wh incremental (56.4 min / 357.20 Wh wall throttled); CLASS\_L\_BACKBONE\_CALIB 60.0 min (360,000 ticks) \= 650.00 Wh wall, 470.00 Wh incremental (141.0 min / 893.00 Wh wall throttled). Tier B vs. Tier A Separation Ratios (INTAKE-ADVSYS-2 / F-02): CLASS\_S / MobileFaceNet \= 12.00x; CLASS\_M / BirdNET+ \= 12.00x; CLASS\_L / BioCLIP \= 15.00x (inside canonical 11.99x to 15.00x band; identical across duration, wall Wh, and incremental Wh). Day 0 Damaged ROSA Power Gating (WLD-PARITY-P1-02): Day 0 damaged solar peak is locked at 400.0 W (plus 19.66 W conservative 35-yr MMRTG floor \= 419.66 W total daylight supply); 380 W applies strictly to the throttled daylight compute load ceiling for both Tier A and Tier B Pod compilation, with a nighttime eclipse hard-gate OFF (queued strictly for illuminated solar windows until stationary storage buffers are commissioned).  
2\. Zone 7B Hard Lockout: In Zone 7B (link\_tier \= NONE, 80 W geothermal tap), compiling and hot-swapping compiled\_skill\_pack slots are strictly locked out. Any compile or swap call returns ERR\_COMPILE\_LINK\_NONE and leaves the prior active slot unchanged.  
3\. SAL-07 Flash Wear Guard: Respects 8.0 GB (12.50%) wear-leveling reserve inside 64.0 GB raw flash. When nand\_pe\_wear \>= 0.80, compilation write-backs batch strictly at macro\_world\_tick \= 2,160,000 (6.0 hr at 100 Hz).

### **24.4 Verification and Executable Spec Check Status**

Status: implemented-unverified.  
Automated Python spec validation (INTAKE-ADVSYS-2 / F-02): PASS (exit code 0). Executed arithmetic verified all Tier A (5.42/3.92, 21.67/15.67, 43.33/31.33 Wh; throttled 70.5/282.0/564.0 s and 7.44/29.77/59.53 Wh), Tier B (65.00/47.00, 260.00/188.00, 650.00/470.00 Wh; 36,000/144,000/360,000 ticks; throttled 14.1/56.4/141.0 min and 89.30/357.20/893.00 Wh), and exact Tier B / Tier A ratios (12.00x, 12.00x, 15.00x) matching LANE-A Section 25.3 and LANE-M Section 25.2.  
End of Section 24 (PROP-SKILL-02).

## **Section: PROP-PERC-04 (Pod-Tier Bounded RSI Blind-Spot Penalties and Unverified Field RSI Rollback Risk: Model Shard and Firmware Contract Slice)**

Status: implemented-unverified (systems\_05\_35, Cluster A/B cross-lane mirror, Doc 08 intake retired-drive-doc, pre-code spec only G-SCOPE-01, zero runtime LLM).  
Verification: Deterministic arithmetic verified via standalone Python script (temp\_5512.py, exit code 0). Mirrors LANE-A Section: PROP-PERC-04 (retired-drive-doc).

### **1\. Deterministic Struct Extensions (Zero Runtime LLM)**

Extends the model\_shard / compiled\_skill\_pack contract with bounded RSI audit fields:  
\- f\_blind\_q16 (uint16, 0 to 65535 representing 0.00 to 1.00 rare failure-log pruning ratio).  
\- penalty\_bps (uint16, 0 to 2000; exact formula round(1500 \* f\_blind \+ 500 \* f\_blind^2)).  
\- rsi\_gate\_state (enum: ALLOW\_SAFE for f\_blind \<= 0.10; WARN\_AUDIT for 0.10 \< f\_blind \<= 0.25; BLOCK\_AUTO\_PROMOTE for f\_blind \> 0.25).  
\- field\_rsi\_step\_k (uint8, count of consecutive unverified onboard self-tuning passes since last Pod SHA-256 verification; resets to 0 on Pod dock scrub).  
\- rollback\_taint\_flag (enum: CLEAN\_POD\_VERIFIED, UNVERIFIED\_BLIND\_SPOT, UNVERIFIED\_FIELD\_DRIFT).  
\- parent\_backbone\_hash (uint64 SHA-prefix lock; rejects cross-agent auxiliary bot/drone shard sync on mismatch).

### **2\. Concrete Failure Modes and Protected Firmware Invariant**

Pod-tier pruning blind spot (N\_total \= 200, N\_routine \= 160, N\_rare \= 40):  
\- p \= 0 / 40 (f\_blind \= 0.00): apparent\_pass \= 0.8200, true\_pass \= 0.8200, penalty\_bps \= 0, ALLOW\_SAFE.  
\- p \= 10 / 40 (f\_blind \= 0.25): apparent\_pass \= 0.8368, true\_pass \= 0.8025, penalty\_bps \= 406, WARN\_AUDIT.  
\- p \= 20 / 40 (f\_blind \= 0.50): apparent\_pass \= 0.8556, true\_pass \= 0.7850, penalty\_bps \= 875, BLOCK\_AUTO\_PROMOTE.  
\- p \= 30 / 40 (f\_blind \= 0.75): apparent\_pass \= 0.8765, true\_pass \= 0.7675, penalty\_bps \= 1406, BLOCK\_AUTO\_PROMOTE.  
\- p \= 40 / 40 (f\_blind \= 1.00): apparent\_pass \= 0.9000, true\_pass \= 0.7500, penalty\_bps \= 2000, BLOCK\_AUTO\_PROMOTE.  
Unverified Field RSI step-drift curve (p\_step\_drift(k) \= min(0.85, 0.08 \* k \+ 0.04 \* k^2)):  
\- k \= 1: p\_step\_drift \= 0.12, cum\_drift\_prob \= 0.1200.  
\- k \= 2: p\_step\_drift \= 0.32, cum\_drift\_prob \= 0.4016.  
\- k \= 3: p\_step\_drift \= 0.60, cum\_drift\_prob \= 0.7606.  
\- k \= 4: p\_step\_drift \= 0.85, cum\_drift\_prob \= 0.9641.  
\- k \= 5: p\_step\_drift \= 0.85, cum\_drift\_prob \= 0.9946.  
Three deterministic field-RSI fault classes (triggered on drift event):  
1\. OBJECTIVE\_DRIFT: Under-weights rare hazard audio to save watt draw, raising ambush/hazard miss rates.  
2\. THRESHOLD\_COLLAPSE: Spikes false alerts or suppresses valid alerts across vision/audio detectors.  
3\. INTERFACE\_BREAKAGE: Shifts embedding coordinates so cached topological node descriptors and auxiliary quadruped shards fail parent\_backbone\_hash compatibility checks.  
Rollback and Safety Isolation:  
Protected Firmware Partition remains strictly read-only across all RSI operations. Rad-hard MCU watchdog (WD_RAIL_BODY_MCU \<= 1.5 W) enforces SAFE\_FALLBACK\_PRIOR\_BACKBONE whenever explicit integer thresholds are crossed: field\_rsi\_step\_k \>= 4 (cumulative drift probability 96.41%) OR unverified\_fault\_count \>= 3 within 1 macro\_world\_tick (2,160,000 base ticks) OR crc32\_mismatch\_count \>= 1 OR sha256\_commit\_ok \== false.  
Option 3 mana-inert start and 2-tick contactor fallback unchanged. Zero runtime LLM; pre-code spec only (G-SCOPE-01). End of PROP-PERC-04.

## **Section: ADVERSARIAL-AUDIT-FIX-2026-12-27**

Status: implemented-unverified (systems\_05\_35; awaiting verifier\_25\_55 review).  
Surgical audit fixes applied in-place from ADVERSARIAL-AUDIT-SYSTEMS-2026-12-27.md (retired-drive-doc):  
\- F-02 \[P0\] (Section 24.3): Reconciled Tier A fast LoRA-only consolidation passes with Tier B full distillation/calibration passes mirrored from LANE-A Section 25.3; added Day 0 Damaged ROSA (400 W) 380 W throttled daylight ceiling and nighttime eclipse hard-gate OFF.  
\- F-06 \[P1\] (Section 24.2): Updated BirdNET+ V3.0 pruned delta to exact 64-byte aligned 1,191,168 B (1.1360 MB, 18,612 blocks of 64 B) yielding 1,191,232 B total pack size.  
\- F-08 \[P1\] (Section PROP-PERC-04): Specified explicit integer watchdog trigger thresholds for SAFE\_FALLBACK\_PRIOR\_BACKBONE (field\_rsi\_step\_k \>= 4, unverified\_fault\_count \>= 3 per macro\_world\_tick, crc32\_mismatch\_count \>= 1, or sha256\_commit\_ok \== false).  
Zero runtime LLM; G-SCOPE-01 honored; zero banned formatting separators.
## Hard-Magic Capability Cost Curve and Irreversible Social Stakes Contract (GAP-MUSH-10)

Status: implemented_unverified (extra_builder_2 producer landing; awaiting independent verifier closure).
Scope: Couples the hard-magic / rune-channel capability cost curve inside LANE-B to irreversible social stakes across narrative passes (zero runtime LLM dependency, zero visual/audio asset contracts, preserves Option 3 mana-inert start and 2-tick contactor fallback).

### 1. Tiered Capability Cost Curve (Bounded Deterministic Tiers)

Every rune-assisted capability operates across four escalating authority tiers governed strictly by bounded energy draw, acoustic/EM signature, and witness exposure state (`witness_class`):

| Tier | Capability Class | Physical Cost Floor | Trace / Witness Signature | Reversible Recovery Path |
| --- | --- | --- | --- | --- |
| `T0_DOMESTIC` | Low-draw utility (warmth, drying, local lamp trim) | Minimal Wh; zero acoustic spike | Private / background noise floor | Full local reset on cooldown |
| `T1_CRAFT` | Workshop shaping, latch release, minor impulse (e.g., 12 J `Palm Shove`) | Moderate Wh; audible clank / heat plume | Inspectable physical mark for 12 turns | Repairable or explainable as standard tooling |
| `T2_COERCIVE` | Long-range force, ward override, sensor blinding, curfew bypass | High Wh + capacitor sag | Persistent EM/residue trace + `witness_class >= LOCAL_PATROL` | Fine, confiscation, or debt bond only; trust ledger penalty persists |
| `T3_SOVEREIGN` | Structural breach, relay seizure, zone-boundary forcing | Peak rail draw + thermal lockout risk | Permanent site record + faction-wide alert propagation | Irreversible social flag; no reload-free reversal inside active run |

### 2. Irreversible Social Stake Coupling Rules

Capability escalation cannot remain socially free. Crossing into `T2_COERCIVE` or `T3_SOVEREIGN` inside populated or observed zones (Act 2+ after `act_2_boundary_crossed == true`) deterministically writes immutable state transitions to the social ledger:

1. **Witness Escalation Gate:** Using `T2_COERCIVE` within active line-of-sight or acoustic range of a `GUILD_OBSERVER`, `CIVIL_MAGISTRATE`, or `CHECKPOINT_SENTRY` increments `suspicion_tier` and locks the affected settlement out of baseline barter discounts until formal restitution is logged.
2. **Institutional Memory Persistence:** `T3_SOVEREIGN` invocations append an irreversible `civic_breach_token` keyed by `(zone_id, pass_index, capability_tier)`. Even after physical cooldown completes, downstream dialogue trees and patrol postures read `civic_breach_token` and refuse neutral fallback greetings.
3. **Collateral Cost Floor (Anti-Trivialization):** No `T3_SOVEREIGN` action may resolve with zero third-party friction. Every resolution specifies at least one non-combat social consequence: revoked access credential, displaced bystander obligation, increased curfew density, or mandatory mediation debt.
4. **Act 1 Preservation Rule:** While `act_2_boundary_crossed == false`, social stake mutations queue zero sapient-witness events and preserve the Act 1 zero-sapient invariant; only physical wear, residue, and machine-log traces persist forward to be read if the player revisits the site after crossing.

### 3. Cross-Pass Escalation Schedule

Across iterative playthrough passes, social consequences compound deterministically rather than resetting to a blank slate:

- **Pass 1 (Local Precedent):** First observed `T2_COERCIVE` triggers warning, fine, or non-lethal arrest recovery (`LANE-J` confiscation hook).
- **Pass 2 (Institutional Adaptation):** Repeated breach in the same district raises baseline checkpoint scrutiny (`+1` detection band) and converts previously open workshops to restricted-hours access.
- **Pass 3+ (Civic Countermeasure):** Unreconciled `civic_breach_token` entries across 2 or more districts trigger hardened ward seals, forcing negotiation, diversion, or low-tier `T0_DOMESTIC`/`T1_CRAFT` workarounds rather than brute-force escalation.

### 4. Deterministic Validation Invariants (HMS-01..04)

- `HMS-01` (No Free Escalation): Every `T2_COERCIVE` and `T3_SOVEREIGN` spec entry must declare at least one nonzero social stake field (`suspicion_delta`, `trust_penalty`, or `civic_breach_token`).
- `HMS-02` (Irreversibility Guarantee): Once written in Act 2+, a `civic_breach_token` cannot be cleared by waiting, sleeping, or zone reload alone; clearance requires an explicit restitution or mediation action record.
- `HMS-03` (Act 1 Isolation): Pre-crossing `act_2_boundary_crossed == false` runs must emit zero sapient witness escalations while still recording deterministic physical traces for future revisiting.
- `HMS-04` (Pure-State Determinism): All cost-to-stake couplings evaluate strictly from bounded integer counters, witness flags, and pass indices with zero runtime LLM calls and zero ungrounded UI/audio dependencies.

## MANA-AMMO-01: Elemental Cartridge Projectiles Catalog and Primer Physics

Owner ticket: `MANA-AMMO-01` (4-axis matrix: 4 x 4 x 4 x 4 = 256 states). Status: `implemented_unverified`.
Cross-references: `MANA-ECON-01` (crystal/casing supply costs), `GEAR-HUMAN-01` (host weapon frames), `BOTW-NEW-01` (wet-surface conductive arc coupling).

### Orthogonal Axes and Exact Member Enums

- `payload_element`: `EXOTHERMIC_FIRE`, `CONDUCTIVE_ARC`, `ENDOTHERMIC_FROST`, `KINETIC_IMPULSE`
- `primer_trigger`: `MECHANICAL_PERCUSSION`, `ELECTRIC_SPARK`, `SALINE_BREAK_SEAL`, `HUMAN_BIOLOGICAL_SPARK`
- `casing_shielding`: `UNPRIMED_FARADAY_POUCH`, `PRIMED_CHAMBERED`, `EXPOSED_BARE_CORE`, `CRACKED_LEAKING`
- `shot_resolution`: `NOMINAL_DISCHARGE`, `THERMAL_BURNOUT_DUD`, `MISFIRE_SCRAP`, `SYMPATHETIC_DETONATION`

### Deterministic State Rules and Illegal Transitions

- Hybrid lock: an Option 3 player bot actor has zero internal biological mana pool and cannot trigger `HUMAN_BIOLOGICAL_SPARK`; it uses `MECHANICAL_PERCUSSION`, `ELECTRIC_SPARK`, or `SALINE_BREAK_SEAL` primers only.
- Chamber gate: `UNPRIMED_FARADAY_POUCH` cannot resolve as `NOMINAL_DISCHARGE` without first transitioning to `PRIMED_CHAMBERED`.
- Wet-condition hazard: `EXPOSED_BARE_CORE` carried in wet or rain-soaked conditions incurs non-zero `MISFIRE_SCRAP` and conductive arc-leak risk governed by `BOTW-NEW-01`.
- Sympathetic risk: `CRACKED_LEAKING` paired with `EXOTHERMIC_FIRE` or `CONDUCTIVE_ARC` elevates `SYMPATHETIC_DETONATION` risk inside unshielded pouches or adjacent ammo racks.

### Distinct Resolution Vectors (Anti-Collapse Baseline)

| Vector (`payload_element`, `primer_trigger`, `casing_shielding`, `shot_resolution`) | Discharge Behavior | Salvage Yield | Bystander Hazard Radius |
| --- | --- | --- | --- |
| (`EXOTHERMIC_FIRE`, `MECHANICAL_PERCUSSION`, `PRIMED_CHAMBERED`, `NOMINAL_DISCHARGE`) | Directed thermal flash and scorch cone; consumes full capsule core | Spent brass/ceramic collar only | 1.5 m forward cone |
| (`CONDUCTIVE_ARC`, `ELECTRIC_SPARK`, `PRIMED_CHAMBERED`, `NOMINAL_DISCHARGE`) | High-voltage arc dart; chains across wet surfaces per `BOTW-NEW-01` | Recoverable copper sleeve | 2.5 m wet-surface ring |
| (`ENDOTHERMIC_FROST`, `SALINE_BREAK_SEAL`, `EXPOSED_BARE_CORE`, `THERMAL_BURNOUT_DUD`) | Rapid frost sink stall; brittle ice glaze forms on breech | Fractured quartz shard | 0.5 m cold-burn contact |
| (`KINETIC_IMPULSE`, `MECHANICAL_PERCUSSION`, `CRACKED_LEAKING`, `SYMPATHETIC_DETONATION`) | Uncontrolled casing rupture inside rack or pouch | Zero intact casing (scrap dust) | 3.0 m shrapnel/impulse burst |

### Economy and Loadout Coupling

Unit replenishment, casing recovery, and raw substrate pricing remain owned by `MANA-ECON-01`; host launcher mass, breech compatibility, and pouch slot limits remain owned by `GEAR-HUMAN-01`.

## GAP-FRIR-07: Post-Prune Zero-Recognition and Delayed-Bond Realization Beats (LANE-B Anchor)

This section dramatizes three concrete post-prune zero-recognition and delayed-bond realization beats anchored to persistent chalk-ward wear and rune-etching artifacts in `LANE-B`, ensuring recognition arrives through physical evidence rather than omniscient exposition.

### Beat 1: Zero-Recognition Re-Entry at a Weathered Chalk Threshold
- **Physical cue**: The bot pauses over a heel-scuffed chalk threshold glyph it etched before pruning; stroke geometry matches its actuator kerf, yet zero active memory index resolves the inscription.
- **Human response**: A younger keeper treats the glyph as anonymous guild folkwork and steps straight over it without acknowledging any debt.
- **Consequence**: The bot logs `provenance=unattributed_legacy` and elects whether to scrub, preserve, or overwrite the mark without knowing whose safety it once protected.

### Beat 2: Delayed-Bond Recognition Through Repair Habit
- **Physical cue**: Years after a pruned branch, the bot repairs a cracked lamp-ward collar using an asymmetric double-knot chalk seal instead of the canonical guild triangle.
- **Human response**: An elderly witness stops mid-sentence, recognizing the irregular corner notch taught only by a missing partner, and names neither the bot nor the past aloud until leaving a fresh stick of chalk on the sill.
- **Consequence**: Bond realization lands in behavior and silence before any dialogue confirms shared history; epistemic isolation holds until the witness chooses to act.

### Beat 3: Asymmetric Mourning Over an Unmatched Inlay Key
- **Physical cue**: The bot extracts a spent calibration rune whose brass rim carries a hand-filed notch meant to prevent a companion's gloves from slipping in winter sleet.
- **Human response**: The bot registers the notch as a manufacturing tolerance defect and queues the piece for standard salvage melt until a town archivist asks to inspect the bevel.
- **Consequence**: Players feel the gap between functional optimization and lived tenderness, motivating later preservation choices without rewriting pruned memory state.

### Continuity & Restraint Checks (GAP-FRIR-07)
- Zero beats restore pruned memory indices directly; realization flows exclusively through observable physical wear, repair habit, and witness action.
- Zero Drive file IDs or narrator voiceover summaries may replace dramatized beat cues.
## DT-SUMMON-VM-OPCODES-01: Rune VM Construct/Summon Opcodes, Budget Accounting, and Blackout Rules

This section defines the deterministic Rune VM opcode interface for binding, tasking, synchronizing, recalling, and despawning constructs under Option 3 mana-inert enforcement and a shared compute/memory/disk resource budget.

### 1. Canonical Construct / Summon Opcode Table

| Opcode | Operands | Preconditions | Budget Delta | Post-State / Return |
| --- | --- | --- | --- | --- |
| `CONSTRUCT_BIND` | `unit_id`, `chassis_ref`, `power_src` | Physical chassis present; `power_src != INTERNAL_BIO_MANA`; active roaming count within squad cap | Reserves `compute_slot`, `mem_slice`, `disk_log_quota` | Returns `BIND_OK` with `handle_id`, or `ERR_BUDGET_EXCEEDED` / `ERR_CAP_EXCEEDED` / `ERR_OPTION3_MANA_FORBIDDEN` |
| `CONSTRUCT_TASK` | `handle_id`, `loop_op`, `target_ref`, `leash_m` | Valid `handle_id`; `loop_op` in `{mine, haul, scout, fight, repair}` | Adds loop tick cost inside reserved `compute_slot` | Dispatches autonomous loop or returns `ERR_ILLEGAL_ORDER` |
| `CONSTRUCT_SYNC_MEM` | `handle_id`, `anchor_id` | Physical proximity to registered sync anchor; `core_intact == true` | Spikes transient `disk_io` / `mem_buf` during copy | Advances `last_sync_checkpoint`; returns `SYNC_OK` or `ERR_ANCHOR_UNREACHABLE` |
| `CONSTRUCT_RECALL` | `handle_id`, `rally_ref` | Valid `handle_id`; unit mobile (`is_stationary == false`) | Holds reserved budget until parked | Aborts active loop, moves unit toward `rally_ref`, enters `hold` |
| `CONSTRUCT_DESPAWN` | `handle_id`, `park_mode` | Clean physical stow/park or vault shutdown (`park_mode` in `{stow_chassis, deactivate_site}`) | Releases `compute_slot` and `mem_slice`; persists synced `disk` records | Clears active handle; un-synced runtime buffers discarded |
| `CONSTRUCT_HALT_SAFE` | `handle_id`, `reason_code` | Triggered automatically by low budget, fault, or `BLACKOUT_POWER_LOSS` | Drops active compute draw to zero-idle | Freezes actuators in safe posture; preserves physical chassis on map |

### 2. Option 3 Mana-Inert Enforcement

Under Option 3, the Rune VM strictly prohibits internal biological mana usage on construct opcodes:

- `INTERNAL_BIO_MANA` and `HYBRID_BIO_PLUS_EXTERNAL` are hard-rejected at `CONSTRUCT_BIND` and `CONSTRUCT_TASK` with `ERR_OPTION3_MANA_FORBIDDEN`.
- Constructs animate and execute strictly via stored electrical/thermal energy, local mechanical actuators, or explicitly supplied external substrates (`EXTERNAL_CRYSTAL_CHALK_ONLY`) when interfacing with carved rune relays.
- Binding a construct never creates a biological mana aura or grants the Option 3 host actor an internal mana pool.

### 3. Shared Compute / Memory / Disk Budget Accounting

All active constructs share one finite onboard resource pool with the host controller (zero free parallel brains):

```text
compute_used + compute_reserve_host <= compute_total
memory_used  + memory_reserve_host  <= memory_total
disk_used    + disk_reserve_host    <= disk_total
```

- **Compute (`compute_units`):** Each active construct task (`mine`, `haul`, `scout`, `fight`, `repair`) reserves a deterministic slice from the host controller budget. Exceeding `compute_total` rejects new binds with `ERR_BUDGET_EXCEEDED` and never silently downgrades safety checks.
- **Memory (`memory_mb`):** Working pathfinding, local hazard maps, and un-synced `diverged_delta` scratch buffers consume shared RAM. Tight memory pressure forces explicit `CONSTRUCT_SYNC_MEM`, `CONSTRUCT_RECALL`, or eviction of low-priority scratch state.
- **Disk (`disk_mb`):** Persistent logs, synced checkpoints, and diagnostic traces share onboard non-volatile storage. When `disk_used` hits capacity, new logs fail closed with `ERR_DISK_FULL` rather than silently overwriting prior synced checkpoints.

### 4. Recall, Despawn, and Blackout Rules

- **No magical teleport despawn:** `CONSTRUCT_DESPAWN` never vaporizes a physical masonry/ceramic golem from arbitrary terrain. It either deactivates the unit in place as an inert physical object (`deactivate_site`) or runs after physical retrieval/stowing (`stow_chassis`).
- **`CONSTRUCT_RECALL` physical transit:** Recall issues a normal pathing return toward `rally_ref`. Blocked routes or exhausted charge leave the unit parked at its last safe coordinate with an explicit abort event.
- **`BLACKOUT_POWER_LOSS` rule:** On sudden host blackout or bus drop:
  1. Every bound active construct executes `CONSTRUCT_HALT_SAFE` locally (no runaway hostile motion, no teleport to base).
  2. Physical chassis remain at their exact world coordinates as salvageable/repairable objects.
  3. Un-synced `diverged_delta` held only in volatile memory is lost on cold reboot unless a physical sync checkpoint (`CONSTRUCT_SYNC_MEM`) had already persisted it to disk.

### 5. Verification Checks (DT-SUMMON-VM-OPCODES-01)

- Confirm all 6 opcodes (`CONSTRUCT_BIND`, `CONSTRUCT_TASK`, `CONSTRUCT_SYNC_MEM`, `CONSTRUCT_RECALL`, `CONSTRUCT_DESPAWN`, `CONSTRUCT_HALT_SAFE`) declare preconditions, budget deltas, and deterministic error codes.
- Verify `INTERNAL_BIO_MANA` fails closed with `ERR_OPTION3_MANA_FORBIDDEN`.
- Verify shared `compute`, `memory`, and `disk` inequalities forbid spawning constructs with zero resource cost.
- Verify `BLACKOUT_POWER_LOSS` triggers `CONSTRUCT_HALT_SAFE` without teleportation or silent un-synced memory preservation.
