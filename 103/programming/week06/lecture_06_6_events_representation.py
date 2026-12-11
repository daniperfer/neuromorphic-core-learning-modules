"""
Lecture 6.6: Working with Event Data — Representations and Processing
"""

# --------------------
# The Raw Event Stream

"""
A DVS sensor outputs events continuously over a USB or MIPI interface.
The raw format from a DVS346 is a sequence of 32-bit words:

| polarity (1 bit) | y address (8 bits) | x address (9 bits) | timestamp (14 bits) |

Timestamps are encoded relative to a reference clock (typically 1 μs resolution).
The raw stream is variable-rate.
This is a fundamentally different data structure from a (T × H × W × C) video tensor
— it has no fixed spatial grid and no fixed time dimension.
"""

# -------------------------------------------------
# Representation 1: Event Frames (Temporal Binning)

"""
The simplest approach is to convert the event stream into fixed-size frames by
accumulating events within fixed time windows.

Advantages: Directly compatible with 2D convolutional neural networks trained on images.
Simple to compute. The resulting frames look visually like edge-detected images of motion.

Disadvantages: Temporal resolution is set by Δt — fast events within the same window
are merged and their relative timing is lost.
Δt is a design parameter with no obvious optimal value.
"""

# -------------------------------
# Representation 2: Time Surfaces

"""
Encodes the timestamp of the most recent event at each pixel, rather than counting events.
For each pixel (x, y) at time T, the time surface value is:

S(x, y, T) = exp(-(T - t_last(x, y)) / τ)

where t_last(x, y) is the timestamp of the most recent event at pixel (x, y),
and τ is a decay time constant.
Pixels that fired recently have values near 1;
pixels that have not fired recently have values near 0.

Advantages: Preserves temporal structure without discarding it.
Captures velocity information implicitly.

Disadvantages: Sensitive to the choice of τ. Single-channel (no polarity).
Not directly compatible with standard CNN architectures.
"""

# -----------------------------
# Representation 3: Voxel Grids

"""
A voxel grid (3D tensor) extends the event frame concept into the time dimension explicitly.
Instead of binning events into time windows, a voxel grid creates B temporal bins and
assigns each event to the appropriate spatial and temporal bin using bilinear interpolation in time:

V[b, y, x] += p_i * max(0, 1 - |t_normalized - b|)

where t_normalized is the event timestamp linearly mapped to the range [0, B-1],
and b iterates over the B temporal bins.

The bilinear interpolation smoothly distributes each event’s contribution
across the two adjacent temporal bins (avoiding the hard boundaries of event frames).

The resulting voxel grid has shape (B × H × W) — a 3D tensor that can be processed by 3D CNNs
or by 2D CNNs applied along the temporal dimension.

Advantages: Preserves temporal ordering within the time window. Soft bin assignment.
Compatible with 3D CNN architectures.

Disadvantages: Higher memory cost than event frames. Still loses sub-bin temporal resolution.
B must be chosen a priori.
"""

# ----------------------------------------------
# On Neuromorphic Hardware: No Conversion Needed

"""
On neuromorphic hardware, the situation is fundamentally different: no data conversion is needed.

The complete data flow on neuromorphic hardware:

DVS pixel fires → (x, y, t, p) event generated
                → USB/AER interface to Loihi host
                → Loihi NoC routing: spike to neuron (y * width + x) + polarity_offset
                → Neurocore receives spike → LIF membrane update
                → If threshold crossed: downstream neuron fires
                → Output layer fires: motion detection result

There are no frames, no tensors, no batch processing.
The timing is entirely determined by when events arrive, and
the chip processes each event the instant it is delivered.
This is the native operating mode in neuromorphic computing.

The conversion representations (event frames, time surfaces, voxel grids) are
not the right way to process event data — they are the pragmatically necessary way, given that
most machine learning infrastructure has not yet been rebuilt for event-based processing.
"""

# ------------------------
# Common Mistakes to Avoid

"""
To overlook the polarity channel when building event frames is a mistake.
Many early papers accumulated ON and OFF events into a single frame.
Separating ON and OFF events into two channels (a 2-channel event frame rather
than a 1-channel count frame) preserves the direction-of-change information and significantly
improves classifier performance on most tasks.
This is straightforward to implement and should be the default.
"""
