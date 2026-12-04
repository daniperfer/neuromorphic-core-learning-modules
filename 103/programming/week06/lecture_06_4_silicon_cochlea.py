"""
Lecture 6.4: The Silicon Cochlea
"""

# ----------------------
# The Biological Cochlea

"""
The cochlea is, in mechanical terms, a biological filter bank: a parallel array of
bandpass filters, each tuned to a different frequency.

Each hair cell responds primarily to one frequency — its characteristic frequency
determined by its position along the basilar membrane. The hair cell’s output is a spike train
whose rate is proportional to the amplitude of the sound at that frequency.
The auditory nerve carries approximately 30,000 individual fibers,
each associated with a specific position along the basilar membrane and
therefore a specific characteristic frequency.

The cochlea’s output is therefore a two-dimensional representation:
frequency (which fiber fires) × time (when and how fast it fires).
This is a tonotopic representation — “tono” meaning frequency, “topic” meaning place.
"""

# -------------------
# The Silicon Cochlea

"""
The silicon cochlea, first described by Richard Lyon and Carver Mead in 1988,
translates the basilar membrane filter bank into analog VLSI circuits.

Core architecture is a cascade of analog lowpass filters,
implemented as transconductance-capacitance (Gm-C) circuits.
Each filter tuned to progressively lower frequencies by
adjusting the transconductance Gm of the amplifier.
The cascade implements a traveling wave that replicates
the dynamics of the basilar membrane:
high-frequency energy extracted at the early stages of the cascade
(near the “base” in the silicon analogy), and the signal that propagates
to later stages has progressively lower frequency content.

The hair cell circuit consists of a half-wave rectifier
(responding to one phase of the oscillation, analogous to
inner hair cells that respond to the deflection of the stereocilia in one direction),
a low-pass filter (integration of the rectified signal, analogous to
the hair cell’s membrane time constant),
and a spike generator (threshold-crossing circuit, analogous to
the ribbon synapse that generates vesicle release).
The spike rate at each stage encodes the energy in the corresponding frequency band.

Modern silicon cochleae typically implement 32 to 64 frequency channels,
covering the speech-relevant range of approximately 100 Hz to 10 kHz.
Each channel produces an independent spike train.
The complete output is a 32×1 or 64×1 array of spike trains,
representing the time-varying frequency content of the input sound in spike format.
"""

# ----------------------------------
# Key Specifications and Comparisons

"""
The NAS chip developed at ETH Zurich and INI Zurich, a modern silicon cochlea:
- Frequency channels: 64
- Frequency range: ~100 Hz – 10 kHz (speech-relevant range)
- Output: 64 independent spike trains, rate-coded
- Power consumption: sub-milliwatt for always-on operation (often 100–500 μW)
- Latency: less than 1 ms from input sound to spike output

For comparison, a conventional digital audio processing pipeline
for keyword detection operates as follows:
microphone → analog-to-digital converter → digital buffer → FFT-based spectrogram computation →
feature extraction → neural network classification.

The ADC and FFT stages alone typically require 20–100 mW.
The “always-on” keyword detection keyword detector on a modern smartphone wakes the main processor
only when the trigger word is detected, consuming about 1–5 mW in always-on mode
— still 2–50× more than a silicon cochlea system.

The energy advantage of the silicon cochlea comes from the analog computation:
operate continuously using small bias currents, without a clock, without a digital FFT,
and without storing and processing large buffers of audio samples.
The output spike trains encode the information needed for speech processing — and nothing else.
"""

# ------------------------
# Common Mistakes to Avoid

"""
Students sometimes describe the silicon cochlea as producing a “spectrogram.”
This comparison is instructive but imprecise. A spectrogram is computed from a digital audio signal
using a windowed FFT — it is a sequence of discrete spectral snapshots
computed at regular intervals. The silicon cochlea produces continuous spike trains with
no windowing and no discrete time steps. The time resolution is limited only by the
spike generation circuit’s refractory period (typically a few milliseconds), not by a window size.
The silicon cochlea’s temporal resolution is therefore finer than a typical spectrogram
for fast transients such as consonant onsets.

For speech processing tasks, 32–64 channels captures the perceptually relevant frequency structure.
The biological auditory nerve’s redundancy serves functions
(noise robustness, intensity coding, fine timing for binaural processing)
that are not necessary for a keyword detector.
The silicon cochlea’s 32 or 64 channels do not represent a severe limitation
compared to the 30,000 fibers of the biological auditory nerve.
"""
