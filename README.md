# ⚙️ Inline-4 Engine Kinematics Simulator

> *Mapping crank angle to piston travel, velocity, and acceleration across a four-cylinder layout.*

An engineering simulation script in Python that models slider-crank kinematics for an **inline four-cylinder (I4)** engine, exports structured data to CSV, and renders visual curves for quick inspection.

---

## 📊 Simulation Snapshot

![Inline-4 Engine Kinematics Plot](engine_kinematics_plot.png)

---

## 📈 Sample Simulation Results (`3000 RPM` | `90 mm` Stroke)

* **Max Stroke (Displacement):** `90.00 mm`
* **Peak Piston Velocity:** `14.81 m/s`
* **Peak Piston Acceleration:** `5819.66 m/s²`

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
| `requirements.txt` | Python dependencies needed to run the simulation |
| `.gitignore` | Ignores cache, virtual environment, and OS clutter files |
| `.gitattributes` | Repository line-ending and file handling rules |

---

## 📐 Simulation Parameters & CSV Columns

### Engine & Simulation Parameters
* **Engine Speed:** `3000 RPM` *(from plot header)*
* **Stroke:** `90 mm` *(from plot header; corresponds to `Cyl2_Disp_mm` starting at `90.000 mm` at `0.0°`)*
* **Crank Angle Step:** `1.0°` (`Crank_Angle_Deg` from `0.0` to `3.0` in sample rows)
* **Connecting Rod Length / Bore / Firing Order:** *Add exact values from `engine_kinematics_simulator.py`*

### CSV Output Schema (`engine_kinematics_data.csv`)

| Column Name | Unit | Sample (`0.0°`–`3.0°`) | Description |
| :--- | :--- | :--- | :--- |
| `Crank_Angle_Deg` | `deg` | `0.0` to `3.0` | Crankshaft angle in degrees |
| `Cyl1_Disp_mm` | `mm` | `0.000` to `0.081` | Cylinder 1 piston displacement in millimeters |
| `Cyl1_Vel_m_s` | `m/s` | `0.000` to `0.969` | Cylinder 1 piston linear velocity in meters per second |
| `Cyl1_Acc_m_s2` | `m/s²` | `5819.66` to `5806.57` | Cylinder 1 piston linear acceleration in meters per second squared |
| `Cyl2_Disp_mm` | `mm` | `90.000` to `89.957` | Cylinder 2 piston displacement in millimeters |
| `Cyl2_Vel_m_s` | `m/s` | `0.000` to `-0.511` | Cylinder 2 piston linear velocity in meters per second |
| `Cyl2_Acc_m_s2` | `m/s²` | `-3062.98` to `-3063.90` | Cylinder 2 piston linear acceleration in meters per second squared |

---

## 🚀 Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt

