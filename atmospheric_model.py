
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Atmospheric model settings
g = 9.80665          # Gravity (m/s^2)
R = 287.05           # Specific gas constant (J/kg/K)
T0 = 288.15          # Sea-level temperature (K)
P0 = 101325          # Sea-level pressure (Pa)
L = 0.0065           # Temperature lapse rate (K/m)

# Load rocket altitude data
csv_file = Path("02_Simulation_Results/Atmospheric_Rocket_Simulation_2.csv")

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

# Calculate ISA atmospheric conditions
altitude = data["Altitude_m"].clip(lower=0)

temperature = T0 - L * altitude

pressure = P0 * (
    temperature / T0
) ** (g / (R * L))

density = pressure / (R * temperature)

# Add atmospheric values to dataset
data["Temperature_C"] = temperature - 273.15
data["Pressure_Pa"] = pressure
data["Air_Density_kg_m3"] = density

# Display results
print("\n===================================")
print(" ATMOSPHERIC MONITORING MODEL")
print("===================================")

print("Maximum rocket altitude:",
      f"{altitude.max():.2f} m")

print("Temperature at maximum altitude:",
      f"{data.loc[altitude.idxmax(), 'Temperature_C']:.2f} °C")

print("Pressure at maximum altitude:",
      f"{data.loc[altitude.idxmax(), 'Pressure_Pa']:.2f} Pa")

print("Air density at maximum altitude:",
      f"{data.loc[altitude.idxmax(), 'Air_Density_kg_m3']:.4f} kg/m^3")

print("\nFirst five atmospheric records:")
print(data[[
    "Time_s",
    "Altitude_m",
    "Temperature_C",
    "Pressure_Pa",
    "Air_Density_kg_m3"
]].head())

# Save atmospheric dataset
output_folder = Path("02_Simulation_Results")
output_file = output_folder / "Atmospheric_Conditions.csv"

data.to_csv(output_file, index=False)

# Save atmospheric graphs
graph_folder = Path("03_Graphs_and_Screenshots")
graph_folder.mkdir(exist_ok=True)

# Temperature vs altitude
plt.figure()
plt.plot(altitude, data["Temperature_C"])
plt.xlabel("Altitude (m)")
plt.ylabel("Temperature (°C)")
plt.title("Atmospheric Temperature vs Altitude")
plt.grid(True)
plt.savefig(graph_folder / "Temperature_vs_Altitude.png", dpi=300)
plt.show()

# Pressure vs altitude
plt.figure()
plt.plot(altitude, data["Pressure_Pa"])
plt.xlabel("Altitude (m)")
plt.ylabel("Pressure (Pa)")
plt.title("Atmospheric Pressure vs Altitude")
plt.grid(True)
plt.savefig(graph_folder / "Pressure_vs_Altitude.png", dpi=300)
plt.show()

# Air density vs altitude
plt.figure()
plt.plot(altitude, data["Air_Density_kg_m3"])
plt.xlabel("Altitude (m)")
plt.ylabel("Air Density (kg/m³)")
plt.title("Atmospheric Air Density vs Altitude")
plt.grid(True)
plt.savefig(graph_folder / "Air_Density_vs_Altitude.png", dpi=300)
plt.show()

print("\nAtmospheric model completed!")
print("Atmospheric CSV and three graphs saved successfully.")
