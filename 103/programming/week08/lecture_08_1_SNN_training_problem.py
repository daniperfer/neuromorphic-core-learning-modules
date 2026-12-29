"""
Lecture 8.1: The SNN Training Problem
"""

# ----------------------------------------------------------
# The Deep Learning Training Machine and Why Spikes Break It

"""
The workhorse of deep learning is backpropagation with gradient descent.
Standard artificial neurons satisfy this because their activation functions
— ReLU, sigmoid, tanh — are designed to be differentiable.

A spiking neuron fires a spike when its membrane potential crosses a threshold,
and produces exactly zero output otherwise. This is a Heaviside step function
— a function that is zero below the threshold and one above it.
The derivative of a step function is zero everywhere except at the threshold itself,
where it is undefined. There is no gradient to compute.
Backpropagation, which depends on gradient computation at every layer, simply breaks.
"""

# -------------------------
# Three Research Directions

"""
Surrogate Gradient Methods:
Replace the spike function with a smooth approximation during the backward pass
— while keeping true spikes during the forward pass.
Networks trained with surrogate gradients on standard benchmarks achieve classification accuracy
competitive with rate-coded ANNs converted to SNNs, while producing genuine spike trains that can
run on neuromorphic hardware.
The choice of surrogate function matters. A function that is too wide spreads gradient signal
too broadly; one that is too narrow provides almost no gradient to neurons far from the threshold.
The triangular surrogate and the fast sigmoid are common choices.

Spike-Timing-Dependent Plasticity as a Local Learning Rule:
STDP has an important property that backpropagation lacks: it is local.
This locality is biologically plausible — real brains do not have a separate error-feedback
pathway — and it is hardware-friendly, since local learning rules can be implemented
directly on chip.
The limitation is scope. STDP works well for shallow, single-layer learning problems and
for unsupervised feature extraction. Scaling STDP to deep networks with many layers and complex
hierarchical structure has proven very difficult. The credit assignment problem — figuring out
how much credit or blame each early-layer synapse deserves for the network’s final output
— is exactly what backpropagation solves through the chain rule of calculus.
STDP has no equivalent mechanism. As of 2026, STDP-based learning has not matched surrogate
gradient methods on standard deep learning benchmarks, though several promising hybrid
approaches are active areas of research.

ANN-to-SNN Conversion
Train a standard artificial neural network using conventional backpropagation,
then convert it to a spiking neural network after training is complete.
Conversion works by reinterpreting the continuous activation values of the ANN neurons as
spike rates. A neuron that would have activation 0.8 in the ANN fires at 80% of its maximum rate
in the SNN. The weights are preserved; only the activation function changes from a smooth curve
to a threshold-and-reset mechanism. The method has real strengths.
The weaknesses are significant. Rate coding requires many timesteps to accurately represent
activation values — a neuron needs to fire many spikes to convey that its rate is 0.73 rather
than 0.74. This means converted SNNs typically require 100 to 1,000 timesteps to match the
accuracy of their ANN counterparts, which imposes a latency penalty. For tasks where
sub-millisecond response is required, this can be prohibitive.
There is also a systematic accuracy gap: the best converted SNNs typically lose 1–3%
classification accuracy compared to the original ANN on standard image benchmarks,
due to the imperfect approximation of continuous activations by discrete spike rates.
"""

# ------------------------
# Common Mistakes to Avoid

"""
SNNs work beautifully for inference; the difficulty is in training.
ANN-to-SNN conversion is not always the right solution. It incurs the rate-coding latency penalty
at inference time. For applications where you need a response in under a millisecond
this latency cost can be unacceptable.
The third mistake is assuming surrogate gradient methods are mathematically sound because they
produce good results. They produce good results empirically, but they are an approximation with
no guarantee of convergence to the same solution that a hypothetical smooth SNN would find.
"""
