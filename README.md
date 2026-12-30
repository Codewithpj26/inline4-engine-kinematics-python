# ⚙️ Inline-4 Engine Kinematics Simulator

> *Mapping crank angle to piston travel, velocity, and acceleration across a four-cylinder layout.*

An engineering simulation script in Python that models slider-crank kinematics for an **inline four-cylinder (I4)** engine, exports structured data to CSV, and renders visual curves for quick inspection.

---

## 📊 Simulation Snapshot

![Inline-4 Engine Kinematics Plot](engine_kinematics_plot.png)

---

## 🔧 How It Works

At its core, piston motion turns rotational crank travel into reciprocating linear motion:

* **Crank Angle ($\theta$):** Sweeps through the cycle to track phase offsets across cylinders.
* **Piston Displacement ($x$):** Captures instantaneous position relative to Top Dead Center (TDC), shaped by crank radius and connecting rod ratio.
* **Piston Velocity & Acceleration:** First and second time derivatives of position—crucial for spotting peak inertial loads and high-stress zones.
* **Inline-4 Phasing:** Models four cylinders operating in concert across the cycle.

---

## 🗂️ What's Inside This Repo

| File | Role in the Pipeline |
| :--- | :--- |
| `engine_kinematics_simulator.py` | Runs the kinematic calculations, writes the CSV dataset, and builds the plot |
| `engine_kinematics_data.csv` | Raw numerical output ready for custom plotting or further analysis |
| `engine_kinematics_plot.png` | Visual summary chart embedded above |
| `.gitattributes` | Repository line-ending and file handling rules |

---

## 🚀 Quickstart

### 1. Install Dependencies
```bash
pip install numpy pandas matplotlib

