"""
Lecture 8.2: Beyond CMOS — Novel Device Physics for Neuromorphic Computing

Current neuromorphic chip — Loihi, TrueNorth, SpiNNaker, Akida — is built from CMOS transistors,
and CMOS transistors have a minimum switching energy that is orders of magnitude higher than the
switching energy of biological ion channels (system-level power gap).
This lecture surveys emerging device technologies — memristors, phase-change memory, and
spintronics. They are not yet ready for volume production, but the trajectory is real.
"""

# ----------------------------
# The Physics of the Power Gap

"""
The ratio: 10 fJ (biology) versus 1–10 pJ (CMOS neuromorphic) is a factor of 100 to 1,000 in
energy per synaptic operation. Multiply this by the tens of billions of synaptic operations per
second in a complex network, and you arrive at the 100,000× system-level power gap.

The root cause is that CMOS logic requires charging and discharging capacitors through resistive
channels, and the CV^2 energy per switching event is set by fundamental physical constants and
supply voltage. Getting below 1 fJ per switching event in CMOS requires supply voltages that create
reliability problems, and is ultimately bounded by the Boltzmann thermal noise floor.

Ion channels operate close to this thermal floor because they exploit concentration gradients
that are maintained by the cell’s metabolic machinery.
"""

# ----------------------------------
# Memristors: Resistance With Memory

"""
The memristor is a two-terminal device whose electrical resistance depends on the history of
current that has flowed through it. Hewlett-Packard researchers demonstrated a physical
implementation in 2008 using titanium dioxide thin films.

The operating principle is resistive switching. A thin film of transition metal oxide
(titanium dioxide, hafnium oxide, tantalum oxide, or others) is sandwiched between two electrodes.
Applying a voltage of the right polarity causes oxygen vacancies in the oxide to drift toward
or away from one electrode, forming or disrupting a conductive filament. The resistance of the
device changes as a result. When the voltage is removed, the conductive filament remains
— the device has “remembered” the applied voltage.
Applying a voltage of opposite polarity reverses the resistance change.

For neuromorphic applications, a memristor’s resistance can serve directly as a synaptic weight.
A high-resistance represents a weak synapse; a low-resistance state represents a strong synapse.
The weight update happens in the device physics — no external logic is needed to set up a weight.
The multiply-accumulate operation that dominates neural network computation becomes,
in a crossbar array of memristors, a simple application of Ohm’s law: current through each device
is proportional to input voltage divided by resistance,
and Kirchhoff’s current law sums these contributions automatically.

The switching energy of a memristor can be as low as 1–100 fJ per operation,
The switching speed can be as fast as nanoseconds.

The challenge is reliability. Memristors suffer from device-to-device variability:
the resistance of a given memristor after programming is not perfectly predictable.
They exhibit temporal drift.
And they can suffer from endurance degradation: the conductive filament mechanism degrades
after many switching cycles.
"""

# --------------------------------------------------
# Phase-Change Memory: Crystalline States as Weights

"""
Phase-change memory (PCM) uses a different physical mechanism: the transition between
amorphous and crystalline states in a chalcogenide material
(typically a germanium-antimony-telluride alloy, GST).
In the crystalline state, the material has low electrical resistance;
in the amorphous state, it has high resistance.
Thee switch between states is controlled by a (high/low) temperature pulse.

IBM Research has developed PCM synaptic devices for neuromorphic applications. They demonstrate:
- approximately 1 pJ per synaptic operation).
- multi-level storage: by precisely controlling the crystallization extent, they can store
multiple bits per device rather than just binary resistance states.
- and 10-year weight retention

The limitation of PCM is write asymmetry: setting the device to amorphous (high-resistance)
requires a brief high-energy pulse, while returning to crystalline requires a longer anneal.
This asymmetry complicates the learning rule implementation, since synaptic potentiation
(strengthening) and depression (weakening) do not have symmetric energy costs.
"""

# ------------------------------------------------
# Spintronic Devices: Computing With Electron Spin

"""
Magnetic tunnel junctions (MTJs) are the most developed spintronic memory device:
two magnetic layers separated by a thin insulating barrier, with electrical resistance
that depends on whether the two magnetic layers’ spin orientations are aligned
(parallel, low resistance) or anti-aligned (antiparallel, high resistance).

Spin-transfer torque (STT) devices can switch the magnetic orientation using spin-polarized
current, enabling programmable resistance states.
The switching energy for MTJ-based synapses can be as low as 1–10 fJ.
Magnetic orientation persists without power — and can be fabricated at high density.

The challenges are switching reliability and the integration of magnetic materials with
standard CMOS fabrication processes. Magnetic materials introduce contamination risks in
standard semiconductor fabs, and the switching dynamics of magnetic systems are
more complex to control precisely.
"""

# ---------------------------------------------------------
# Worked Example: Energy Scaling Across Device Technologies

"""
The biological fly brain’s actual power for the lobula plate is estimated at well under 0.1 mW
— consistent with our biological estimate.
A memristor-based implementation at best-case switching energy could match this.
PCM brings us within 100×. Current CMOS is 1,000× away.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Novel device technologies will NOT simply replace CMOS entirely in neuromorphic systems.
In practice, the most likely path is integration. The realistic near-term outcome is hybrid chip
designs where the energy-intensive synaptic computation is off-loaded to memristive crossbars
while CMOS handles the rest (pike routing, learning rule computation, and input/output).

Novel device variability is NOT a fatal flaw.
Brains appear to be robust to this variability through redundancy, population coding, and the
statistical nature of their computations. Neuromorphic systems built from variable devices may
similarly benefit from algorithmic approaches that are robust to device noise, rather
than requiring memristors to behave extremely precise.
"""
