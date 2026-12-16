"""
Lecture 7.1: Neuromorphic Vision Processing — Seeing Like a Fly, at the Speed of Life

This first lecture focuses on neuromorphic vision: the use of
Dynamic Vision Sensor (DVS) cameras paired with neuromorphic chips to perform
- optical flow estimation,
- object tracking, and
- gesture recognition
at latencies and power levels that frame-based systems cannot match.
"""

# --------------------------------------------------
# The Frame Camera’s Fundamental Problem — Revisited

"""
The question for this lecture is: what can a neuromorphic system do with that event stream
that a GPU cannot? The answer turns out to be quite a lot, and the reason has everything
to do with how motion information is encoded in biological and neuromorphic systems.
"""

# --------------- SOME APPLICATIONS -----------------------------------------------------

# -----------------------------------------------
# Optical Flow: Motion Encoded in Time, Not Space

"""
Optical flow is the apparent motion of visual features across a scene
— the pattern of velocities at each pixel. It is how a fly knows
- which direction it is moving (optic flow for self-motion estimation),
- whether an object is approaching (looming detection), and
- which way to steer to avoid a wall.

The canonical neuromorphic approach to optical flow estimation,
developed by researchers at the University of Zurich and ETH Zurich,
is to treat the event stream as a spatiotemporal point cloud and
fit planes to clusters of events.
Each plane’s slope encodes a velocity, can be implemented directly
on a neuromorphic chip as a network of spiking neurons with learned time constants
— no frame accumulation required. The result is optical flow estimates
with latency measured in microseconds, not milliseconds.
"""

# ---------------------------------------------------------
# Gesture Recognition: The Human-Computer Interface Problem

"""
The DVS generates events only when motion occurs, and the neuromorphic chip processes
those events spike-by-spike. When there is no hand motion, there are no events, and
the chip performs essentially no computation.
IBM’s TrueNorth chip has been demonstrated for gesture recognition tasks drawing under 25 mW total.
"""

# -----------------------------------------------------
# Object Detection and Tracking: The Latency Imperative

"""
Frame-based object detection is a well-solved problem at the algorithm level
(YOLO, SSD, and similar architectures achieve high accuracy), but it has a hard latency floor:
you cannot detect an object faster than your camera captures a frame.

The DVS provides an event-by-event update as the object moves, enabling tracking systems
to predict object position with temporal resolution in the microsecond range.

At the University of Zurich, researchers demonstrated a DVS-based ball tracking system
that follows a ball thrown at several meters per second, generating a trajectory prediction
that frame-based systems would miss entirely in the first 16.7 ms window. The system uses
a small spiking neural network on a neuromorphic chip to accumulate events and fit a trajectory
— effectively implementing the same computation that
the fly’s H1 neuron (discussed in Week 4) performs for wide-field motion.
"""

# -----------------
# The Fly Benchmark

"""
We have replicated the fly’s timing. We have not yet replicated its efficiency.
That gap is not a failure — it is the research frontier. The fly has 500 million years of
evolutionary optimization. We have had neuromorphic chips for roughly 30 years.
"""

# ------------------------
# Common Mistakes to Avoid

"""
A common misconception is that DVS cameras make object detection easy because
“you just connect the events to a neural network.” The spatiotemporal structure of
event data is fundamentally different from frame data, and
algorithms designed for frames perform poorly on raw event streams. Effective neuromorphic vision
requires either converting events to a representation that conventional networks can process
(event frames, time surfaces) — losing some temporal advantage in the process
— or designing networks that process asynchronous spike trains natively. Neither is trivially easy.

A second mistake is assuming that higher event density always means better information.
An extremely bright, high-contrast scene can saturate a DVS
with tens of millions of events per second.
spatial and temporal filtering of the event stream before it reaches the chip.
"""
