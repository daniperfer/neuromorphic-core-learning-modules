"""
Lecture 6.5: The Silicon Retina — History, Biology, and the DVS as Descendant
"""

# -------------------------------------------
# The Vertebrate Retina as a Computing Device

"""
Sheet of neural tissue approximately 0.5 mm thick, containing five layers of cells:

1. Photoreceptors (rods and cones):
Convert light into graded electrical signals.
Cones for daylight color vision (three types: S, M, L for short, medium, and long wavelengths).
Rods handle low-light vision.

2. Horizontal cells:
Laterally connected cells that mediate the spatial averaging of photoreceptor
signals across a wide neighborhood. Their inhibitory output creates the surround
component of the center-surround receptive field.

3. Bipolar cells:
Carry signals from photoreceptors (modulated by horizontal cell inhibition) to the inner retina.
ON bipolar cells are depolarized by light increase;
OFF bipolar cells are depolarized by light decrease.

4. Amacrine cells:
Some are critical for motion detection
(starburst amacrine cells compute a local motion signal).
Others set the gain of bipolar → ganglion cell synapses.

5. Retinal ganglion cells (RGCs):
The output neurons of the retina.
Their axons form the optic nerve.
Each RGC has a receptive field which responds to luminance contrast rather than absolute luminance.
There are approximately 20 distinct types of RGC in the primate retina,
each selective for a different feature:
ON-center sustained, OFF-center sustained, ON-center transient, direction-selective, etc.

By the time signals leave the retina, they have been processed through five neural layers,
spatial averaging has been applied, ON/OFF separation has occurred, and motion-selective
responses have been generated.
The brain receives a pre-processed representation of the visual scene.
"""

# -----------------------------------------
# Mead and Mahowald’s Silicon Retina (1988)

"""
Implemented the first three layers of the vertebrate retina in analog CMOS:
photoreceptors, horizontal cells, and bipolar cells.

The chip implemented a hexagonal array of pixels (inspired by the hexagonal packing
of cones in the primate fovea). Each pixel contained:

1. Logarithmic photoreceptor:
A phototransistor operating in subthreshold produced a voltage
proportional to log(luminance), analogous to the cone’s response.

2. Resistive network (horizontal cell analogue):
Resistors connecting neighboring pixels allowed lateral averaging of the log-luminance signal.
The “surround” component of the center-surround operation.

3. Bipolar cell analogue:
The difference between the pixel’s own log luminance (center) and
the resistively averaged neighborhood value (surround) produced the center-surround output.
This output was near zero for uniform illumination (no contrast),
positive for a bright spot on a dark background (ON-center response),
and negative for a dark spot on a bright background (OFF-center response).

The chip did not include ganglion cells (and therefore did not generate spikes).
Implements retina’s key spatial computation — local contrast enhancement — in analog silicon
using subthreshold transistor physics.
"""

# ---------------------------------------------
# The DVS as a Descendant of the Silicon Retina

"""
The silicon retina computed spatial center-surround contrast.
The DVS focuses specifically on temporal contrast — change in luminance over time.

The biological analogy:
- the silicon retina implemented the horizontal cell pathway (spatial surround);
- the DVS implements the temporal differentiation performed by the LMC in the fly’s lamina.
Both are center-surround operations, but in different dimensions — space and time respectively.

DVS produces discrete events at the moment of temporal contrast change.
This made the DVS output compatible with spike-based neuromorphic hardware
(the analog-output silicon retina was not).

1988 — Silicon retina (Mead & Mahowald):
Analog, continuous output; spatial center-surround; retinal computation implemented in CMOS.

1990s — Temporal contrast work (Delbruck):
Focus on the temporal derivative pathway; early chips with analog temporal differentiation.

1999 — First event-based chip concepts:
Threshold-crossing event generation from the temporal contrast signal.

2008 — DVS128 (Lichtsteiner, Posch, Delbruck):
Complete asynchronous event camera with digital (x, y, t, p) output.

2014 — DAVIS (Brandli et al.): Hybrid DVS + APS sensor.

2020s — Commercial event cameras (Prophesee, IniVation, Samsung):
Production-grade sensors for automotive and consumer markets.
"""

# --------------------------------------------
# Center-Surround Processing in Modern Silicon

"""
While the DVS chose temporal contrast as its specialization,
the silicon retina’s spatial center-surround computation has continued to be developed
in what are called “silicon retina” chips.

Modern implementations (for example, Giacomo Indiveri at ETH Zurich
and André van Schaik at Western Sydney University) implement the full five-layer retinal circuit.
The fact that silicon retina chips can implement direction selectivity in analog CMOS,
consuming sub-milliwatt power, illustrates the potential:
sensory pre-processing that currently requires large digital convolutional networks
could potentially be moved to the sensor itself, with the neuromorphic chip receiving
only the high-level feature responses rather than raw pixel values.
"""

# -------------------------------------------------------------
# Worked Example: Tracing the Biological-to-Silicon Translation

"""
The silicon retina and DVS are complementary descendants of the same biological system.
The silicon retina captured the spatial processing
(photoreceptors + horizontal cells + bipolar cells);
the DVS captured the temporal processing (photoreceptors + LMC-equivalent + spike generation).
"""

# ------------------------
# Common Mistakes to Avoid

"""
The silicon retina is optimized for spatial contrast at a single instant;
the DVS is optimized for temporal contrast asynchronously.
"""
