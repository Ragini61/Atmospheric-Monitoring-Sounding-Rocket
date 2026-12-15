
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(
    page_title="Atmospheric Monitoring Rocket",
    page_icon="🚀",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

SIMULATION_FILE = (
    BASE_DIR / "02_Simulation_Results" /
    "Atmospheric_Rocket_Simulation_2.csv"
)

ATMOSPHERIC_FILE = (
    BASE_DIR / "02_Simulation_Results" /
    "Atmospheric_Conditions.csv"
)

# -------------------------------
# LOAD DATA
# -------------------------------
@st.cache_data
def load_flight_data():
    df = pd.read_csv(
        SIMULATION_FILE,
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
    return df

@st.cache_data
def load_atmospheric_data():
    return pd.read_csv(ATMOSPHERIC_FILE)

# -------------------------------
# DASHBOARD TITLE
# -------------------------------
st.title("🚀 Atmospheric Monitoring Sounding Rocket")
st.subheader("Virtual Flight Simulation & Atmospheric Analysis")

st.info(
    "Dashboard based on OpenRocket simulation and "
    "theoretical ISA atmospheric calculations. "
    "It does not display live ESP32 sensor measurements."
)

# -------------------------------
# CHECK FILES
# -------------------------------
if not SIMULATION_FILE.exists():
    st.error(f"Flight CSV not found: {SIMULATION_FILE}")
    st.stop()

if not ATMOSPHERIC_FILE.exists():
    st.error(f"Atmospheric CSV not found: {ATMOSPHERIC_FILE}")
    st.stop()

flight = load_flight_data()
atmosphere = load_atmospheric_data()

# -------------------------------
# FLIGHT SUMMARY
# -------------------------------
max_altitude = flight["Altitude_m"].max()
max_velocity = flight["Total_velocity_mps"].max()
max_acceleration = flight["Total_acceleration_mps2"].max()
flight_duration = flight["Time_s"].max()
apogee_time = flight.loc[
    flight["Altitude_m"].idxmax(), "Time_s"
]

st.header("Flight Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Maximum Altitude", f"{max_altitude:.2f} m")
c2.metric("Maximum Velocity", f"{max_velocity:.2f} m/s")
c3.metric("Maximum Acceleration", f"{max_acceleration:.2f} m/s²")
c4.metric("Flight Duration", f"{flight_duration:.2f} s")

st.write(f"**Time to apogee:** {apogee_time:.2f} seconds")

# -------------------------------
# FLIGHT GRAPHS
# -------------------------------
st.header("Flight Simulation Graphs")

tab1, tab2, tab3 = st.tabs(
    ["Altitude", "Velocity", "Acceleration"]
)

with tab1:
    fig, ax = plt.subplots()
    ax.plot(flight["Time_s"], flight["Altitude_m"])
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Altitude (m)")
    ax.set_title("Altitude vs Time")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

with tab2:
    fig, ax = plt.subplots()
    ax.plot(
        flight["Time_s"],
        flight["Total_velocity_mps"]
    )
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Velocity vs Time")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

with tab3:
    fig, ax = plt.subplots()
    ax.plot(
        flight["Time_s"],
        flight["Total_acceleration_mps2"]
    )
    ax.set_xlabel("Time (seconds)")
    ax.set_ylabel("Acceleration (m/s²)")
    ax.set_title("Acceleration vs Time")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

# -------------------------------
# ATMOSPHERIC MONITORING
# -------------------------------
st.header("Atmospheric Conditions (ISA Model)")

max_altitude_index = atmosphere["Altitude_m"].idxmax()
max_atmosphere = atmosphere.loc[max_altitude_index]

a1, a2, a3 = st.columns(3)

a1.metric(
    "Temperature at Apogee",
    f'{max_atmosphere["Temperature_C"]:.2f} °C'
)

a2.metric(
    "Pressure at Apogee",
    f'{max_atmosphere["Pressure_Pa"]:.2f} Pa'
)

a3.metric(
    "Air Density at Apogee",
    f'{max_atmosphere["Air_Density_kg_m3"]:.4f} kg/m³'
)

atab1, atab2, atab3 = st.tabs(
    ["Temperature", "Pressure", "Air Density"]
)

with atab1:
    fig, ax = plt.subplots()
    ax.plot(
        atmosphere["Altitude_m"],
        atmosphere["Temperature_C"]
    )
    ax.set_xlabel("Altitude (m)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Temperature vs Altitude")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

with atab2:
    fig, ax = plt.subplots()
    ax.plot(
        atmosphere["Altitude_m"],
        atmosphere["Pressure_Pa"]
    )
    ax.set_xlabel("Altitude (m)")
    ax.set_ylabel("Pressure (Pa)")
    ax.set_title("Pressure vs Altitude")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

with atab3:
    fig, ax = plt.subplots()
    ax.plot(
        atmosphere["Altitude_m"],
        atmosphere["Air_Density_kg_m3"]
    )
    ax.set_xlabel("Altitude (m)")
    ax.set_ylabel("Air Density (kg/m³)")
    ax.set_title("Air Density vs Altitude")
    ax.grid(True)
    st.pyplot(fig)
    plt.close(fig)

# -------------------------------
# DATA TABLE
# -------------------------------
st.header("Simulation Data")

if st.checkbox("Show flight data"):
    st.dataframe(flight, use_container_width=True)

if st.checkbox("Show atmospheric data"):
    st.dataframe(atmosphere, use_container_width=True)

st.success("Dashboard loaded successfully!")
st.caption(
    "Project: Atmospheric Monitoring Sounding Rocket | "
    "Data source: OpenRocket + ISA atmospheric model"
)
