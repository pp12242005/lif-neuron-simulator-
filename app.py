import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="LIF Neuron Simulator v2", page_icon="🧠", layout="wide")

st.title("🧠 Interactive Leaky Integrate-and-Fire (LIF) Neuron Simulator — v2")
st.markdown(
    """
    Models a single biological neuron as an **RC membrane circuit** with **refractory cooldown**, 
    optional **noisy synaptic input**, and a live **F–I (Firing Rate vs. Current) curve**.
    """
)

# Sidebar controls
st.sidebar.header("Biophysical Parameters")
I_ext = st.sidebar.slider("Injected Current, I (nA)", min_value=0.0, max_value=5.0, value=2.5, step=0.1)
R_m = st.sidebar.slider("Membrane Resistance, R_m (MΩ)", min_value=5.0, max_value=20.0, value=10.0, step=1.0)
tau_m = st.sidebar.slider("Membrane Time Constant, τ_m (ms)", min_value=5.0, max_value=30.0, value=10.0, step=1.0)
v_thresh = st.sidebar.slider("Spike Threshold, V_th (mV)", min_value=-60.0, max_value=-40.0, value=-50.0, step=1.0)

st.sidebar.header("v2 Realism Controls")
t_ref = st.sidebar.slider("Refractory Period (ms)", min_value=0.0, max_value=5.0, value=2.0, step=0.5)
noise_std = st.sidebar.slider("Synaptic Noise Level (nA)", min_value=0.0, max_value=2.0, value=0.4, step=0.1)

# Fixed baseline parameters
v_rest = -70.0
v_reset = -75.0
v_spike = 30.0
dt = 0.1
T = 200.0
time = np.arange(0, T, dt)

def simulate_lif(current, r_m, tau, v_th, ref_ms, noise_amp, seed=42):
    rng = np.random.default_rng(seed)
    v = np.zeros_like(time)
    v[0] = v_rest
    spike_times = []
    ref_steps = int(ref_ms / dt)
    ref_counter = 0

    for t in range(1, len(time)):
        if ref_counter > 0:
            v[t] = v_reset
            ref_counter -= 1
            continue

        # Add Gaussian synaptic noise (scaled for discrete time step)
        noisy_I = current + rng.normal(0.0, noise_amp)
        dv = (-(v[t - 1] - v_rest) + r_m * noisy_I) / tau
        v[t] = v[t - 1] + dv * dt

        if v[t] >= v_th:
            v[t - 1] = v_spike
            v[t] = v_reset
            spike_times.append(time[t])
            ref_counter = ref_steps

    firing_rate = len(spike_times) / (T / 1000.0)
    return v, spike_times, firing_rate

# Run main simulation
v, spike_times, firing_rate = simulate_lif(I_ext, R_m, tau_m, v_thresh, t_ref, noise_std)
rheobase = (v_thresh - v_rest) / R_m

# Metrics row
col1, col2, col3 = st.columns(3)
col1.metric("Total Spikes", f"{len(spike_times)}")
col2.metric("Firing Rate", f"{firing_rate:.1f} Hz")
col3.metric("Rheobase (Min. Current to Spike)", f"{rheobase:.2f} nA")

# Plot 1: Membrane Potential Over Time
fig1, ax1 = plt.subplots(figsize=(10, 4))
ax1.plot(time, v, color="#1f77b4", linewidth=1.6, label="Membrane Potential $V(t)$")
ax1.axhline(v_thresh, color="#d62728", linestyle="--", linewidth=1.2, label=f"Threshold ({v_thresh} mV)")
ax1.axhline(v_rest, color="gray", linestyle=":", linewidth=1.0, label=f"Resting ({v_rest} mV)")
ax1.set_xlabel("Time (ms)")
ax1.set_ylabel("Membrane Potential (mV)")
ax1.set_title("Neuron Membrane Potential Over Time (with Refractory Period & Noise)")
ax1.set_ylim(-85, 45)
ax1.legend(loc="upper right")
ax1.grid(alpha=0.25)
st.pyplot(fig1)

# Plot 2: F-I Curve (Firing Rate vs. Injected Current)
st.subheader("F–I Curve (Firing Rate vs. Injected Current)")
currents = np.linspace(0.0, 5.0, 51)
rates = [simulate_lif(c, R_m, tau_m, v_thresh, t_ref, noise_std)[2] for c in currents]

fig2, ax2 = plt.subplots(figsize=(10, 3.5))
ax2.plot(currents, rates, color="#2ca02c", linewidth=2.0, label="Firing Rate (Hz)")
ax2.axvline(rheobase, color="#d62728", linestyle="--", linewidth=1.2, label=f"Rheobase ({rheobase:.2f} nA)")
ax2.scatter([I_ext], [firing_rate], color="#ff7f0e", s=80, zorder=5, label=f"Current Setting ({I_ext:.1f} nA → {firing_rate:.1f} Hz)")
ax2.set_xlabel("Injected Current, I (nA)")
ax2.set_ylabel("Firing Rate (Hz)")
ax2.set_title("Neuron Input–Output Relationship (F–I Curve)")
ax2.legend(loc="upper left")
ax2.grid(alpha=0.25)
st.pyplot(fig2)

with st.expander("What's New in v2 (Plain-English Guide)"):
    st.markdown(
        """
        * **Refractory Period:** Real neurons can't fire back-to-back instantly. After each spike, `ref_counter` holds the neuron at `-75 mV` for a brief cooldown (`t_ref` ms).
        * **Synaptic Noise:** Real brain cells receive constant tiny random inputs. Setting noise above `0.0` adds small random jitters to the incoming current so spikes aren't perfectly robotic.
        * **F–I Curve:** Sweeps the current from `0` to `5 nA` to show the exact input–output curve—flat below **Rheobase**, then rising until the **refractory period** limits the maximum firing rate.
        """
    )
