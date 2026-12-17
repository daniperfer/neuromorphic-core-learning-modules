"""
Lecture 7.3: Autonomous Vehicles and Edge Computing — Processing at the Speed of the Road
"""

# --------------------------------------
# The Autonomous Vehicle Sensing Problem

"""
Modern autonomous vehicles use a combination of cameras, LiDAR, radar, and ultrasonic sensors.

Cameras provide the richest scene understanding but are limited by frame rate.
LiDAR provides accurate depth but is expensive, mechanically complex, and power-hungry.
Radar is robust in adverse weather but low-resolution.

Event cameras introduce a fourth option:
high-temporal-resolution,
low-latency optical sensing that operates at microsecond timescales,
consumes low power,
and handles high dynamic range (bright sun and deep shadow in the same scene).
"""

# ----------------------------------------------
# Edge Computing: The Intelligence at the Sensor

"""
The case for edge computing is power and latency.
The neuromorphic chip is the natural edge compute unit for event-camera data.
The total camera+chip system draws ~240 mW — less than a smartphone.

Compare this to a GPU-based alternative: a mobile GPU (e.g., NVIDIA Jetson Nano)
draws 5–10 W and still introduces frame-based processing latency.

The neuromorphic edge node delivers lower latency at 25–50× lower power.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Neuromorphic chips have much tighter worst-case latency bounds (than GPUs)
because their computation time scales with event rate, not with image resolution.

The neuromorphic advantage is most compelling in the specific latency-critical sub-tasks
(emergency braking trigger, pedestrian detection onset) rather than in full scene understanding.

Edge neuromorphic processing reduces bandwidth, but it does not eliminate the need for cloud
connectivity. The neuromorphic edge node handles the time-critical, low-level processing;
cloud systems handle the time-tolerant, high-level learning.
These roles are complementary, not competitive.
"""
