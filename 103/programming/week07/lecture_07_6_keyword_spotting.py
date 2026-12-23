"""
Lecture 7.6: Keyword Spotting and Always-On Audio — The Neuromorphic Hearing Aid in Your Pocket
"""

# -------------------------
# The Keyword Spotting Task

"""
Keyword spotting (KWS) — the detection of a specific spoken word or phrase in a continuous audio
stream — is a classic low-power inference problem:

Always-on:
The system must listen continuously; the keyword can occur at any time.
Low latency:
Detection must occur within ~200 ms of keyword completion (user experience requirement).
Low power:
Must not meaningfully drain a battery-powered device.
High accuracy:
False negative rate (missing the keyword) and false positive rate (triggering without a keyword)
must both be low.
These requirements are jointly satisfied by the neuromorphic approach.
"""

# ----------------------------------------------------------
# The Silicon Cochlea → Neuromorphic Chip Pipeline for Audio

"""
The keyword spotting system processes these spike trains through three stages:

Stage 1 — Feature Extraction (silicon cochlea):
Audio input is converted to a 32–64 channel spike rate representation
— the neuromorphic equivalent of a mel-frequency spectrogram, but produced by analog circuits
in real time without any digital computation. Power: ~200 μW.

Stage 2 — Temporal Pattern Detection (spiking neural network):
A spiking neural network (SNN) receives the spike trains from all cochlea channels simultaneously
and detects the temporal pattern of spectral activation that characterizes the target keyword.
The SNN is typically a recurrent or feedforward network with 200–500 neurons,
implemented on a TrueNorth, Loihi, or Akida chip. Power: ~50–200 μW.

Stage 3 — Decision (threshold detection):
A simple threshold circuit monitors the SNN’s output neuron and triggers when the accumulated
spike count exceeds the keyword detection threshold. When triggered, the main processor wakes up
to handle the detected command. Power: ~0 μW at rest, brief spike on wake event.

Total always-on power: ~200–400 μW.
"""

# ----------------------------------------
# Worked Example: Battery Life Calculation

"""
A hearing aid contains a 100 mAh zinc-air coin cell battery (3.6 V nominal → 360 mWh of energy).

Baseline hearing aid DSP power draw: 1.5 mW (audio processing, compression, directional microphone)

Conventional KWS (DSP-based): 15 mW additional Total with conventional KWS: 16.5 mW
Battery life: 360 mWh / 16.5 mW = 21.8 hours ≈ less than 1 day

With neuromorphic KWS (silicon cochlea + SNN): Neuromorphic KWS: 0.3 mW additional Total: 1.8 mW
Battery life: 360 mWh / 1.8 mW = 200 hours ≈ 8.3 days
"""

# ----------------------------------
# IBM TrueNorth for Keyword Spotting

"""
IBM demonstrated keyword spotting on TrueNorth achieving over 95% accuracy on standard benchmark
datasets at a total power consumption of ~45 pJ per spike classified
— a figure that translates to roughly 45 μW at typical speech spike rates of ~1 million spikes
per second. Together with the silicon cochlea, the complete always-on system draws ~250 μW.

The TrueNorth system’s accuracy is competitive with conventional deep learning models
that use hundreds of times more power.
"""

# ------------------------------------
# Hearing Aids: The Killer Application

"""
Hearing aids are arguably the application where neuromorphic audio processing will have
the largest near-term impact, for three reasons.

1. power is the defining constraint.
Hearing aids are among the most power-constrained consumer electronics devices.

2. the processing requirement is naturally neuromorphic.
The biological auditory system that hearing aids are trying to augment processes sound
as spike trains — exactly what the silicon cochlea produces.

3. adaptive processing matters.
In noisy environments — restaurants, crowds, loud machinery — conventional hearing aids struggle
to selectively amplify speech over background noise. An adaptive neuromorphic hearing aid using
STDP to learn the spectral and temporal signature of the user’s specific listening environment
can improve noise suppression without explicit programming.
"""

# -----------------------------
# IoT and Wearable Applications

"""
Any battery-powered device that must listen for voice commands faces the same power tradeoff:
conventional DSP is too power-hungry for always-on operation; neuromorphic systems are not.
Agricultural sensors, environmental monitors, factory floor noise detectors,
wildlife monitoring systems — any application where an audio event triggers
a data recording, an alert, or a device activation.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Fixed filter bank is NOT a limitation compared to a learned spectrogram representation:
The silicon cochlea’s filter bank is biologically motivated — it matches the frequency-response
properties of the human cochlear basilar membrane, which is itself optimized for speech
discrimination. For speech-focused applications, the fixed neuromorphic filter bank is typically
not a bottleneck. For highly non-speech-like targets (detecting a specific machine sound in an
industrial environment), a more flexible frequency representation may be warranted.

Privacy/Security
Neuromorphic KWS systems that perform all processing on-chip (no audio data leaves the device
until a keyword is confirmed) offer stronger privacy guarantees than cloud alternatives.
"""
