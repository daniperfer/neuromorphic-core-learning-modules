"""
Lecture 7.4: Drone and Aerial Navigation
"""

# ----------------------------------------
# Optical Flow Navigation: How Insects Fly

"""
Optic flow provides three critical pieces of information without GPS,
without maps, and
without explicit depth sensors:

Altitude estimation:
When an insect flies at constant altitude over a textured ground,
the optic flow speed is inversely proportional to the flight altitude.
Fast optic flow → low altitude; slow optic flow → high altitude.

Collision avoidance:
Expansion of optic flow in the forward field (objects growing larger in the visual field)
signals an approaching obstacle. The time-to-contact τ = 1/(rate of image expansion) gives
a direct estimate of time to collision without any explicit distance measurement.

Corridor centering:
When flying through a corridor, the optic flow from the left wall and right wall
should be equal if the drone is centered.
"""

# -------------------------------------------
# The University of Zurich Event Camera Drone

"""
The University of Zurich Robotics and Perception Group (RPG) has produced some of the most
impressive demonstrations of event camera-based drone navigation. Their work on ego-motion
estimation — estimating the drone’s own velocity and rotation from DVS events alone
— achieves accuracy competitive with IMU-based systems at a fraction of the computational cost.

The DVS camera generates an event stream that feeds into a lightweight spiking neural network
running on an FPGA. The network estimates the drone’s angular velocity from the rotational
component of the optical flow and its translational velocity from the translational component.
"""

# ----------------------------------------
# Swarm Robotics: Many Drones, Each a Node

"""
An emerging application that further emphasizes the neuromorphic power advantage is drone swarms
— coordinated groups of MAVs performing collective tasks:
mapping, search and rescue, agricultural monitoring.
Each drone in a swarm must maintain awareness of its neighbors’ positions and intentions
(to avoid collisions) while pursuing its individual task.

Biological swarms solve this coordination problem with simple local rules:
each individual responds to the position and velocity of its nearest neighbors.
The collective behavior emerges from the local interactions, not from a central controller.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Robust neuromorphic drone systems fuse DVS-based optical flow with IMU accelerometers and
gyroscopes, using a spiking neural network that integrates both sensor streams and resolves
conflicts through temporal weighting.

Mechanical isolation between the rotors and the camera mount becomes necessary — which adds weight.
The optimal neuromorphic MAV design trades off weight, vibration isolation, and sensing quality
simultaneously, not just minimizing weight.

Most neuromorphic chips have a finite event processing bandwidth
(Loihi 1: ~1.6 billion synaptic operations per second; Akida: comparable). For a fast-flying drone
in a cluttered environment, the event processing budget can be saturated. Effective systems
include spatial and temporal event filtering.
"""
