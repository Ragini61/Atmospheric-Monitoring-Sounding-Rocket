import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project data file
csv_file = Path("02_Simulation_Results/Atmospheric_Rocket_Simulation_2.csv")

# Read OpenRocket simulation data
data = pd.read_csv(
    csv_file,
    skiprows=6,
    comment="#",
    header=None,
    names=[
        "Time_s",
        "Altitude_m",
        "Vertical_velocity_mps",
        "Total_velocity_mps",
        "Vertical_acceleration_mps2",
        "Total_acceleration_mps2"
    ]
)

# Calculate flight parameters
max_altitude = data["Altitude_m"].max()
max_velocity = data["Total_velocity_mps"].max()
max_acceleration = data["Total_acceleration_mps2"].max()
flight_duration = data["Time_s"].max()

apogee_row = data.loc[data["Altitude_m"].idxmax()]
max_velocity_row = data.loc[data["Total_velocity_mps"].idxmax()]

# Display results
print("\n====================================")
print(" ATMOSPHERIC SOUNDING ROCKET ANALYSIS")
print("====================================")

print(f"Total data records       : {len(data)}")
print(f"Maximum altitude        : {max_altitude:.2f} m")
print(f"Maximum total velocity  : {max_velocity:.2f} m/s")
print(f"Maximum total acceleration: {max_acceleration:.2f} m/s^2")
print(f"Simulation duration     : {flight_duration:.2f} seconds")

print(f"Time at apogee          : {apogee_row['Time_s']:.2f} seconds")
print(f"Time at maximum velocity: {max_velocity_row['Time_s']:.2f} seconds")

# Create output folder
graph_folder = Path("03_Graphs_and_Screenshots")
graph_folder.mkdir(exist_ok=True)

# Graph 1: Altitude vs Time
plt.figure()
plt.plot(data["Time_s"], data["Altitude_m"])
plt.title("Rocket Altitude vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Altitude (metres)")
plt.grid(True)
plt.savefig(graph_folder / "Altitude_vs_Time.png", dpi=300)
plt.show()

# Graph 2: Velocity vs Time
plt.figure()
plt.plot(data["Time_s"], data["Total_velocity_mps"])
plt.title("Rocket Velocity vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")
plt.grid(True)
plt.savefig(graph_folder / "Velocity_vs_Time.png", dpi=300)
plt.show()

# Graph 3: Acceleration vs Time
plt.figure()
plt.plot(data["Time_s"], data["Total_acceleration_mps2"])
plt.title("Rocket Acceleration vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s^2)")
plt.grid(True)
plt.savefig(graph_folder / "Acceleration_vs_Time.png", dpi=300)
plt.show()

print("\nAll three graphs saved successfully!")
print("Check the 03_Graphs_and_Screenshots folder.")3:10 PM 12/12/2026