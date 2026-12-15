# Atmospheric-Monitoring-Sounding-Rocket

**A Software-Based Sounding Rocket Simulation, Flight Data Analysis and Atmospheric Monitoring Project**

## 1. Project Overview

The Atmospheric Monitoring Sounding Rocket project focuses on designing and analysing a sounding rocket using OpenRocket simulation and Python-based data processing.

The project combines rocket design, simulated flight performance analysis, atmospheric modelling and an interactive dashboard to study the rocket's flight behaviour and atmospheric conditions at different altitudes.

The project uses simulated flight data and a theoretical atmospheric model. It is a software-based educational project and does not represent a physically launched rocket or real-time sensor measurements.

## 2. Objectives

- Design a sounding rocket using OpenRocket.
- Analyse rocket flight performance through simulation.
- Study rocket stability using Centre of Gravity (CG) and Centre of Pressure (CP).
- Process simulated flight data using Python.
- Estimate atmospheric temperature, pressure and density at different altitudes.
- Develop an interactive dashboard for visualising simulation results.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| OpenRocket | Rocket design and flight simulation |
| Python | Data processing and analysis |
| Pandas | CSV data handling |
| NumPy | Numerical calculations |
| Matplotlib | Graph generation |
| Streamlit | Interactive dashboard |

## 4. Project Methodology

The project was completed through the following stages:

1. **Rocket Design:** Developed the rocket configuration in OpenRocket, including the nose cone, body tube, fins, motor mount, payload and recovery components.

2. **Motor Selection:** Evaluated the rocket configuration through repeated design and simulation analysis before selecting the simulation motor configuration.

3. **Flight Simulation:** Simulated the rocket flight and exported the flight data as a CSV file.

4. **Stability Analysis:** Evaluated the relationship between the Centre of Gravity and Centre of Pressure and calculated the static stability margin.

5. **Python Flight Analysis:** Processed the simulated flight data to calculate important performance parameters and generate graphs.

6. **Atmospheric Modelling:** Applied the International Standard Atmosphere (ISA) lower-troposphere model to estimate atmospheric conditions at different altitudes.

7. **Dashboard Development:** Developed a Streamlit dashboard to display flight performance, atmospheric parameters and graphs.

## 5. Rocket Stability Analysis

The final design measurements are:

| Parameter | Value |
|---|---:|
| Centre of Gravity (CG) | 18.8 cm |
| Centre of Pressure (CP) | 23.9 cm |
| CG–CP separation | 5.1 cm |
| Rocket body diameter | 5.0 cm |
| Calculated static margin | 1.02 calibers |
| Reported OpenRocket stability | Approximately 1.00 caliber (14.3%) |

### Static Margin Calculation

Static margin is calculated as:

Static Margin = (CP − CG) / Body Diameter

= (23.9 − 18.8) / 5.0

= 5.1 / 5.0

= **1.02 calibers**

The positive static margin indicates that the Centre of Gravity is ahead of the Centre of Pressure in the standard OpenRocket convention.

This is a simulation-based static stability result and does not independently guarantee stable physical flight.

## 6. Flight Simulation Results

The selected OpenRocket simulation produced the following results:

| Performance Parameter | Result |
|---|---:|
| Maximum altitude | 93.15 m |
| Maximum total velocity | 32.97 m/s |
| Maximum total acceleration | 137.69 m/s² |
| Time to apogee | 4.95 s |
| Total simulation duration | 20.73 s |
| Ground-hit velocity | 6.428 m/s |

**Simulation configuration:** Estes C5-3 motor, as recorded for the analysed simulation.

These values are predictions from the OpenRocket simulation, not measurements from an actual rocket flight.

## 7. Atmospheric Modelling

A Python-based atmospheric model was developed using the ISA lower-troposphere equations.

The model estimates:

- Atmospheric temperature
- Atmospheric pressure
- Air density

### Atmospheric Conditions at Maximum Altitude

| Parameter | Result |
|---|---:|
| Maximum altitude | 93.15 m |
| Temperature | 14.39 °C |
| Pressure | 100211.00 Pa |
| Air density | 1.2141 kg/m³ |

The atmospheric values are theoretical estimates calculated from altitude using the ISA model. They are not actual sensor readings.

## 8. Graphical Analysis

The project generates the following graphs:

### Flight Performance Graphs

- Altitude vs Time
- Velocity vs Time
- Acceleration vs Time
- OpenRocket vertical motion simulation

### Atmospheric Analysis Graphs

- Temperature vs Altitude
- Pressure vs Altitude
- Air Density vs Altitude

The graphs help visualise changes in rocket flight parameters and estimated atmospheric conditions throughout the simulated flight.

## 9. Interactive Dashboard

A Streamlit dashboard was developed to present the simulation and atmospheric analysis results.

The dashboard provides:

- Important flight performance metrics
- Maximum altitude and velocity
- Acceleration analysis
- Atmospheric temperature, pressure and density
- Flight and atmospheric graphs
- Visual interpretation of the simulation results

### Run the Dashboard

Install the required Python packages:

```bash
pip install pandas numpy matplotlib streamlit
```

Run the dashboard from the project directory:

```bash
python -m streamlit run rocket_dashboard.py
```

The dashboard will open in your default web browser.

## 10. Repository Structure

```text
Atmospheric-Monitoring-Sounding-Rocket/
│
├── 01_Rocket_Design/
│   └── Atmospheric_Monitoring_Rocket.ork
│
├── 02_Simulation_Results/
│   ├── Atmospheric_Conditions.csv
│   └── Atmospheric_Rocket_Simulation_2.csv
│
├── 03_Graphs_and_Screenshots/
│   ├── Altitude_vs_Time.png
│   ├── Velocity_vs_Time.png
│   ├── Acceleration_vs_Time.png
│   ├── Temperature_vs_Altitude.png
│   ├── Pressure_vs_Altitude.png
│   └── Air_Density_vs_Altitude.png
│
├── atmospheric_model.py
├── rocket_flight_analysis.py
├── rocket_dashboard.py
├── README.md
└── requirements.txt
```

*The directory listing describes the intended organisation; only files actually uploaded to the repository are available to evaluators.*

## 11. Project Outcomes

The project successfully demonstrates a complete software-based workflow involving:

- Rocket configuration and design using OpenRocket.
- Simulated flight performance analysis.
- Static stability calculation using CG and CP measurements.
- Python-based flight data processing.
- Theoretical atmospheric condition estimation.
- Interactive visualisation through a Streamlit dashboard.

The results provide an integrated view of rocket design, simulated flight behaviour and atmospheric analysis.

## 12. Limitations

- No physical rocket was manufactured or launched as part of this project.
- Flight performance values are simulation-based.
- Atmospheric conditions are estimated using the ISA model.
- No real-time ESP32 sensor measurements or telemetry are included.
- Actual flight stability and performance have not been experimentally validated.

## 13. Future Scope

- Integration of physical atmospheric sensors such as temperature and pressure sensors.
- ESP32-based payload development.
- Real-time telemetry and wireless data transmission.
- Comparison of simulated atmospheric estimates with experimental measurements.
- Advanced flight simulation and performance analysis.

## 14. Conclusion

The Atmospheric Monitoring Sounding Rocket project demonstrates how rocket design software, numerical analysis, atmospheric modelling and interactive data visualisation can be integrated into a single engineering workflow.

By combining OpenRocket simulations with Python-based analysis and a Streamlit dashboard, the project provides a structured approach to studying simulated rocket performance and atmospheric conditions.

---

**Project Type:** Software-Based Engineering Simulation and Analysis  
**Primary Tools:** OpenRocket, Python and Streamlit  
**Simulation Data:** OpenRocket flight simulation  
**Atmospheric Model:** International Standard Atmosphere (ISA)
