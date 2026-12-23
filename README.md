# 🧠 Interactive Leaky Integrate-and-Fire (LIF) Neuron Simulator (v2)

A computational neuroscience proof-of-work project modeling a single biological neuron as an **RC membrane circuit** with **refractory cooldown**, optional **noisy synaptic input**, and a live **F–I (Firing Rate vs. Current) curve**. Built with Python, NumPy, Matplotlib, and Streamlit.

**Live Demo:** [Launch the Interactive Simulator](https://vtkcb3vfpcxjxth2av77hf.streamlit.app)

## What You Can Do
- Open the left sidebar (`>>`) and adjust **Injected Current ($I_{\text{ext}}$)**, **Membrane Resistance ($R_m$)**, **Membrane Time Constant ($\tau_m$)**, and **Spike Threshold ($V_{\text{th}}$)** in real time.
- Toggle **Refractory Period (ms)** to simulate the brief cooldown where a neuron cannot fire back-to-back.
- Adjust **Synaptic Noise Level (nA)** to replace perfectly robotic firing with biologically realistic irregular spiking.
- View the live **F–I Curve**, which sweeps injected current from `0` to `5 nA` to visualize the neuron's input–output relationship and **Rheobase** threshold.

## Mathematical Model
$$\tau_m \frac{dV}{dt} = -(V - V_{\text{rest}}) + R_m \big(I_{\text{ext}} + \eta(t)\big)$$

Where $\eta(t)$ represents Gaussian synaptic noise. When $V(t) \ge V_{\text{th}}$, a spike is recorded, the membrane resets to $V_{\text{reset}}$, and the neuron enters an absolute refractory period.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
