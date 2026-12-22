"""
Lecture 7.5: Brain-Machine Interfaces and Neural Prosthetics — Closing the Biological Loop
"""

# ----------------------------------------
# The Neural Interface Latency Requirement

"""
Biological neural circuits operate on millisecond timescales. Any artificial system
interfacing with these biological circuits must match their timescales.
Neuromorphic processors handle this naturally. For the lightweight classification and decoding
networks used in neural prosthetics, neuromorphic processing latency is typically 1–3 ms
— comfortably within biological timescales.
"""

# ---------------------------------------------------------------
# The Cochlear Implant: The Silicon Cochlea in Medical Deployment

"""
The cochlear implant is the most successful neural prosthetic in history.
Modern cochlear implants use DSP-based signal processing chips that consume a few milliwatts
in a behind-the-ear processor, with a separate implanted receiver. The frontier challenge is
making the signal processing smarter: conventional implants lose a great deal of the temporal
fine structure of speech (the precise timing of amplitude peaks within each frequency band),
which is why cochlear implant users often struggle in noisy environments and with music.
Neuromorphic processing, using silicon cochlea principles to generate spike trains that
preserve the temporal fine structure, is an active research direction for next-generation implants.

The silicon cochlea front end has 64 frequency channels from 100 Hz to 10 kHz.
These must be mapped to 22 electrodes. For each electrode channel, the neuromorphic processor
computes the mean spike rate of the corresponding silicon cochlea channels and maps it to
a stimulation pulse rate.

The critical timing requirement: this mapping must execute with < 3 ms latency to avoid perceptible
audio delay. A neuromorphic chip processing 64 silicon cochlea spike streams in parallel, computing
channel means, and outputting 22 stimulation signals can complete this computation in ~1 ms.
A conventional DSP performing the same computation requires ~5–10 ms.
"""

# -------------------------------------------------------------
# Retinal Prosthetics: Spiking Stimulation of the Visual System

"""
Retinal prosthetics use electrode arrays placed on the retina to stimulate retinal ganglion cells
(they are event-driven neurons — they respond with bursts of spikes to changes in illumination)
in patients with degenerated photoreceptors.
An external camera captures video (DVS camera), a processing unit converts it
to stimulation patterns, and the electrode array delivers electrical pulses to the
remaining viable retinal cells.
"""

# -----------------------------------------
# Motor Prosthetics: Decoding Neural Intent

"""
The most demanding BMI application is motor prosthetics — decoding the neural signals in the motor
cortex that represent intended movement and translating them into prosthetic limb control.
This is challenging:
- motor cortex activity is noisy,
- population-coded (movement intent is encoded across hundreds of neurons, not in a single), and
- dynamic (the encoding changes over days and weeks as the brain adapts).

The path is:
record from an electrode array implanted in motor cortex, amplify and digitize the neural signals,
decode the population activity into a movement command, and send that command to
the prosthetic limb
— all in real time, with under 5 ms latency.

Population decoding from spiking neural activity is exactly the computation that SNNs are designed
to perform. A neuromorphic decoding network can  output a movement estimate with ~1 ms latency.

A decoding network that updates its weights via STDP can track the slow drift of neural
encoding without requiring explicit daily recalibration by a clinician.
"""

# --------------------------------------------------
# Closing the Loop: From Silicon to Biology and Back

"""
BMIs do something more remarkable (than previous applications as robotics, UAVs, ADAs):
they use silicon to reconnect with the biological systems that inspired the silicon in
the first place. The neuromorphic device must speak the language of biology:
spike trains, asynchronous events, millisecond-scale timing.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Electrode count is not the bottleneck — signal processing quality and
stimulation specificity are. The biological neurons respond to temporal precision,
not just electrode density.

Designing a closed-loop neuromorphic prosthetic requires the full pipeline:
bidirectional communication with the biological nervous system,
real-time processing in both directions,
and latency well under the ~50 ms threshold for perceptible feedback delay.
"""
