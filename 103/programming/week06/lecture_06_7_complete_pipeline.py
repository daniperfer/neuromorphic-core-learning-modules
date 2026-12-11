"""
Lecture 6.7: The Complete Sensor–Hardware Pipeline
"""

# ------------------------------------
# The Biological System: One More Time

"""
Stage 1 — Photoreceptors
Stage 2 — LMCs (Large Monopolar Cells)
Stage 3 — Medulla neurons (T4 and T5 cells)
Stage 4 — Lobula plate tangential cells (LPTCs)
Stage 5 — Motor output

This five-stage pipeline converts ambient light into a motion-selective motor
command in approximately 20–30 ms. Power consumption of the entire visual system:
estimated at a few microwatts
"""

# ----------------------------------
# The Silicon System: Stage by Stage

"""
Stage 1 → DVS pixel (log photoreceptor)
— sensor power typically exceeds chip power for event cameras.

Stage 2 → DVS pixel (temporal differentiation + event generation)
Stage 3 → Neuromorphic chip input neurons + first processing layer
Stage 4 → Trained direction-selective layer: A second layer of neurons, trained
to be direction-selective, receives input from the first layer via learned synaptic weights.
The weights implement the Hassenstein-Reichardt EMD principle: a neuron selective for rightward
motion receives excitatory input from neurons slightly to the left
(representing “what was just there”) and delayed excitatory input from neurons directly ahead.
When an edge moves rightward, these two inputs arrive coincidentally, causing
the direction-selective neuron to fire.
This is exactly the STDP-based learning discussed in Week 4, Lecture 4.3

Stage 5 → Output layer: Wide-field integration neurons sum the activity of direction-selective
neurons across the visual field, analogous to the fly’s LPTCs.
This output can drive a motor controller or a navigation planner.
"""

# -------------------------------------------------------
# Preview: Week 7 — What You Can Build With This Pipeline

"""
Application case studies:

Autonomous vehicles: detect pedestrians and obstacles.
Robotics: DVS sensors on robotic manipulators track fast-moving objects for catching and assembly.
Drone navigation: Tiny drones (10–50g) use DVS + neuromorphic chips for visual navigation.
Prosthetics: Neural prostheses require sensory feedback with biological latencies.
"""

# -------------------------------------------------------------------
# Worked Example: Designing a DVS + Akida System for Drone Navigation

"""
Processing: A small convolutional SNN with two layers. Output: 5 neurons
(forward clear, obstacle left, obstacle right, obstacle above, obstacle below).
"""

# ------------------------
# Common Mistakes to Avoid

"""
Neuromorphic chip interface almost always requires some host-side processing:
event filtering (removing hot pixels and background noise),
address remapping (translating pixel coordinates to neuron addresses),
and sometimes event downsampling.

The sensor and chip must be co-designed, matching the sensor’s resolution
and event rate to the chip’s neuron count and throughput.

The weights in the direction-selective layer have to come from somewhere
— either hardcoded (like a Hassenstein-Reichardt detector) or learned
(via on-chip STDP or offline training and weight transfer).
The learning mechanisms from Week 4 are not just conceptually relevant to Week 6
— they are operationally necessary to make the pipeline work.
"""
