"""
4-Cylinder Reciprocating Engine Kinematics & Dynamics Simulator
Author: Prathamesh Hatgine
Description:
    Models the slider-crank mechanism of a 4-cylinder inline (I4) engine
    (firing order 1-3-4-2), computing piston displacement, velocity,
    and acceleration as a function of crank angle, and exporting a
    summary plot and CSV dataset.
"""

import csv
import math
import numpy as np
import matplotlib.pyplot as plt


class Inline4EngineSimulator:
    def __init__(self, crank_radius_m=0.045, conrod_length_m=0.145, rpm=3000):
        self.r = crank_radius_m          # Crank radius (half of stroke) [m]
        self.l = conrod_length_m         # Connecting rod length [m]
        self.rpm = rpm                   # Engine speed [RPM]
        self.omega = (2 * math.pi * rpm) / 60.0  # Angular velocity [rad/s]
        self.ratio = self.r / self.l     # Rod ratio (r / l)

        # Inline-4 phase offsets (degrees): Cylinders 1 & 4 move together, 2 & 3 offset by 180 deg
        self.phase_offsets_deg = {
            "Cylinder 1": 0,
            "Cylinder 2": 180,
            "Cylinder 3": 180,
            "Cylinder 4": 0,
        }

    def piston_kinematics(self, theta_rad):
        """
        Compute piston displacement (from TDC), velocity, and acceleration
        using exact slider-crank equations.
        """
        sin_t = np.sin(theta_rad)
        cos_t = np.cos(theta_rad)
        root = np.sqrt(1.0 - (self.ratio * sin_t) ** 2)

        # Displacement measured downward from Top Dead Center (TDC)
        displacement = self.r * (1.0 - cos_t) + self.l * (1.0 - root)

        # Velocity [m/s]
        velocity = self.r * self.omega * (sin_t + (self.ratio * sin_t * cos_t) / root)

        # Acceleration [m/s^2]
        term1 = cos_t
        term2 = (self.ratio * (cos_t**2 - sin_t**2)) / root
        term3 = ((self.ratio**3) * (sin_t**2) * (cos_t**2)) / (root**3)
        acceleration = self.r * (self.omega**2) * (term1 + term2 + term3)

        return displacement, velocity, acceleration

    def simulate(self, start_deg=0, end_deg=720, step_deg=1):
        angles_deg = np.arange(start_deg, end_deg + step_deg, step_deg)
        results = {"crank_angle_deg": angles_deg}

        for cyl_name, offset in self.phase_offsets_deg.items():
            theta = np.deg2rad(angles_deg + offset)
            disp, vel, acc = self.piston_kinematics(theta)
            results[cyl_name] = {
                "displacement_mm": disp * 1000.0,
                "velocity_m_s": vel,
                "acceleration_m_s2": acc,
            }
        return results

    def export_csv(self, results, filename="engine_kinematics_data.csv"):
        angles = results["crank_angle_deg"]
        with open(filename, mode="w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Crank_Angle_Deg",
                "Cyl1_Disp_mm", "Cyl1_Vel_m_s", "Cyl1_Acc_m_s2",
                "Cyl2_Disp_mm", "Cyl2_Vel_m_s", "Cyl2_Acc_m_s2",
            ])
            for i in range(len(angles)):
                writer.writerow([
                    f"{angles[i]:.1f}",
                    f"{results['Cylinder 1']['displacement_mm'][i]:.3f}",
                    f"{results['Cylinder 1']['velocity_m_s'][i]:.3f}",
                    f"{results['Cylinder 1']['acceleration_m_s2'][i]:.2f}",
                    f"{results['Cylinder 2']['displacement_mm'][i]:.3f}",
                    f"{results['Cylinder 2']['velocity_m_s'][i]:.3f}",
                    f"{results['Cylinder 2']['acceleration_m_s2'][i]:.2f}",
                ])
        print(f"Saved dataset to {filename}")

    def plot_results(self, results, filename="engine_kinematics_plot.png"):
        angles = results["crank_angle_deg"]
        c1 = results["Cylinder 1"]
        c2 = results["Cylinder 2"]

        fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
        fig.suptitle(
            f"Inline-4 Engine Kinematics ({self.rpm} RPM | Stroke: {self.r*2000:.0f} mm)",
            fontsize=13, fontweight="bold"
        )

        # Displacement
        axes[0].plot(angles, c1["displacement_mm"], label="Cyl 1 & 4", color="#1f77b4", linewidth=2)
        axes[0].plot(angles, c2["displacement_mm"], label="Cyl 2 & 3", color="#ff7f0e", linestyle="--", linewidth=2)
        axes[0].set_ylabel("Displacement (mm)")
        axes[0].legend(loc="upper right")
        axes[0].grid(True, alpha=0.3)

        # Velocity
        axes[1].plot(angles, c1["velocity_m_s"], label="Cyl 1 & 4", color="#1f77b4", linewidth=2)
        axes[1].plot(angles, c2["velocity_m_s"], label="Cyl 2 & 3", color="#ff7f0e", linestyle="--", linewidth=2)
        axes[1].set_ylabel("Velocity (m/s)")
        axes[1].grid(True, alpha=0.3)

        # Acceleration
        axes[2].plot(angles, c1["acceleration_m_s2"], label="Cyl 1 & 4", color="#1f77b4", linewidth=2)
        axes[2].plot(angles, c2["acceleration_m_s2"], label="Cyl 2 & 3", color="#ff7f0e", linestyle="--", linewidth=2)
        axes[2].set_ylabel("Acceleration (m/s²)")
        axes[2].set_xlabel("Crank Angle (degrees)")
        axes[2].grid(True, alpha=0.3)

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.savefig(filename, dpi=150)
        plt.close()
        print(f"Saved plot to {filename}")


def main():
    sim = Inline4EngineSimulator(crank_radius_m=0.045, conrod_length_m=0.145, rpm=3000)
    results = sim.simulate(start_deg=0, end_deg=720, step_deg=1)

    c1_disp = results["Cylinder 1"]["displacement_mm"]
    c1_vel = results["Cylinder 1"]["velocity_m_s"]
    c1_acc = results["Cylinder 1"]["acceleration_m_s2"]

    print("--- 4-Cylinder Engine Simulation Summary ---")
    print(f"Max Stroke (Displacement): {np.max(c1_disp):.2f} mm")
    print(f"Peak Piston Velocity:      {np.max(np.abs(c1_vel)):.2f} m/s")
    print(f"Peak Piston Acceleration:  {np.max(np.abs(c1_acc)):.2f} m/s^2")

    sim.export_csv(results)
    sim.plot_results(results)


if __name__ == "__main__":
    main()
