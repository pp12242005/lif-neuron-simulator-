# lif-neuron-simulator-
# 🧠 Interactive Leaky Integrate-and-Fire (LIF) Neuron Simulator

A computational neuroscience proof-of-work project modeling a single biological neuron as an **RC membrane circuit** with a spike threshold and reset mechanism, built with Python, NumPy, Matplotlib, and Streamlit.

**Live Demo:** [Launch the Interactive Simulator](https://vtkcb3vfpcxjxth2av77hf.streamlit.app)

## What You Can Do
- Open the left sidebar (`>>`) and adjust **Injected Current ($I_{\text{ext}}$)**, **Membrane Resistance ($R_m$)**, **Membrane Time Constant ($\tau_m$)**, and **Spike Threshold ($V_{\text{th}}$)** in real time.
- Watch the transition from **sub-threshold integration** (flat curve below threshold) to **action potential firing**.
- Automatically calculate the neuron's **Rheobase** (minimum current required to fire) and **Firing Rate (Hz)**.

## Mathematical Model
$$\tau_m \frac{dV}{dt} = -(V - V_{\text{rest}}) + R_m I_{\text{ext}}$$

When $V(t) \ge V_{\text{th}}$, a spike is recorded and the membrane potential resets to $V_{\text{reset}}$.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
