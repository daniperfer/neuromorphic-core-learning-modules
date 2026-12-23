"""
Lecture 7.2: Neuromorphic Robotics — Moving Through the World Without a Clock

This lecture examines how neuromorphic computing is being applied to robotic systems.
In every case, the neuromorphic advantage is the same: event-driven sensing and spike-based
computation eliminate the latency overhead that makes conventional robotic systems feel sluggish
in a fast-changing physical world.
"""

# --------------------------------------
# The Latency Problem in Robotic Control

"""
Consider the physical constraints of a robotic arm trying to catch a ball thrown at 10 m/s
(about 22 mph — a relatively casual throw).
In the 16.7 ms between frames of a 60 fps camera, the ball travels: 10 m/s × 0.0167 s = 16.7 cm
A DVS camera reduces this uncertainty by three orders of magnitude. DVS events are generated
with ~20 μs latency, during which the ball travels: 10 m/s × 0.00002 s = 0.2 mm.
"""

# ---------------------------------------------------
# Central Pattern Generators: Walking Without a Brain

"""
A central pattern generator is a neural circuit that produces rhythmic, coordinated output
— walking, swimming, breathing — without requiring a central clock
or a moment-to-moment command signal.

Implementing a CPG as a spiking neural network is natural: the CPG is a network of excitatory
and inhibitory LIF neurons (exactly the neurons you worked with in Week 3)
with specific connectivity that produces mutual inhibition and rebound excitation
— the neural mechanism that generates oscillation.
"""

# ----------------------------
# Neuromorphic Tactile Sensing

"""
Neuromorphic tactile sensing applies the same event-driven principle to touch.
The fingertip skin of humans and other primates contains mechanoreceptors
— sensory neurons that respond to deformation, vibration, and texture with spike trains
whose timing encodes the stimulus properties.
Slow adapting receptors fire continuously under sustained pressure (encoding force magnitude).
Fast adapting receptors fire only at the onset and offset of contact (encoding contact events).
These response types are directly analogous to the ON and OFF polarities of the DVS camera:
one encodes sustained state, the other encodes change.

The connection to Week 4’s plasticity is direct: a robotic gripper that uses
STDP (Spike Timing Dependent Plasticity) to learn the characteristic slip signatures of
different object materials can adapt its grip control policy to new objects without
explicit programming — acquiring, through experience, the sensitivity that
human hands develop in early childhood.
"""

# ------------------------
# Common Mistakes to Avoid

"""
The CPG is NOT a fixed-frequency oscillator, it is an adaptive circuit.

Spiking neural networks are NOT inherently slower than conventional control systems.
The perceived “slowness” of neuromorphic systems often comes from suboptimal hardware interfaces
(digital conversion overhead) rather than from the neural computation itself.
"""
