import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="LIF Neuron Simulator", page_icon="🧠", layout="wide")

st.title("Interactive Leaky Integrate-and-Fire (LIF) Neuron Simulator")
st.markdown(
    """
    A computational neuroscience project modeling a single biological neuron 
    as an **RC membrane circuit** with a spike threshold and reset mechanism.
    """
)

st.sidebar.header("Biophysical Parameters")
I_ext = st.sidebar.slider("Injected Current, I (nA)", min_value=0.0, max_value=5.0, value=1.8, step=0.1)
R_m = st.sidebar.slider("Membrane Resistance, R_m (MΩ)", min_value=5.0, max_value=20.0, value=10.0, step=1.0)
tau_m = st.sidebar.slider("Membrane Time Constant, τ_m (ms)", min_value=5.0, max_value=30.0, value=10.0, step=1.0)
v_thresh = st.sidebar.slider("Spike Threshold, V_th (mV)", min_value=-60.0, max_value=-40.0, value=-50.0, step=1.0)

v_rest = -70.0
v_reset = -75.0
v_spike = 30.0
dt = 0.1
T = 200.0

time = np.arange(0, T, dt)
v = np.zeros_like(time)
v[0] = v_rest
spike_times = []

for t in range(1, len(time)):
    dv = (-(v[t - 1] - v_rest) + R_m * I_ext) / tau_m
    v[t] = v[t - 1] + dv * dt

    if v[t] >= v_thresh:
        v[t - 1] = v_spike
        v[t] = v_reset
        spike_times.append(time[t])

firing_rate = len(spike_times) / (T / 1000.0)

col1, col2, col3 = st.columns(3)
col1.metric("Total Spikes", f"{len(spike_times)}")
col2.metric("Firing Rate", f"{firing_rate:.1f} Hz")
rheobase = (v_thresh - v_rest) / R_m
col3.metric("Rheobase (Min. Current to Spike)", f"{rheobase:.2f} nA")

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(time, v, color="#1f77b4", linewidth=1.8, label="Membrane Potential $V(t)$")
ax.axhline(v_thresh, color="#d62728", linestyle="--", linewidth=1.2, label=f"Threshold ({v_thresh} mV)")
ax.axhline(v_rest, color="gray", linestyle=":", linewidth=1.0, label=f"Resting ({v_rest} mV)")
ax.set_xlabel("Time (ms)")
ax.set_ylabel("Membrane Potential (mV)")
ax.set_title("Neuron Membrane Potential Over Time")
ax.set_ylim(-85, 45)
ax.legend(loc="upper right")
ax.grid(alpha=0.25)

st.pyplot(fig)

with st.expander("Scientific Model & Caveats"):
    st.markdown(
        r"""
        * **Differential Equation:** $\tau_m \frac{dV}{dt} = -(V - V_{\text{rest}}) + R_m I_{\text{ext}}$
        * **Biological Insight:** If $I_{\text{ext}} \times R_m$ is less than $(V_{\text{th}} - V_{\text{rest}})$, the neuron stays sub-threshold and does not fire.
        * **Limitation:** Does not yet include an absolute refractory period or Hodgkin-Huxley ion-channel conductances.
        """
    )
