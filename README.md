# AeroFlow Analytics

## Overview

AeroFlow Analytics is a Python-based turbomachinery performance analysis platform designed to evaluate aerodynamic flow data and compare turbine design configurations.

The application converts engineering measurements into meaningful aerodynamic performance metrics using fluid mechanics principles, enabling engineers to analyze pressure behavior, flow acceleration, mass flow characteristics, and design improvements through an interactive dashboard.

---

## Key Features

### Aerodynamic Performance Analysis

* Static pressure analysis
* Dynamic pressure calculation
* Total pressure evaluation
* Pressure ratio computation
* Velocity gain analysis
* Mass flow rate calculation
* Pressure coefficient distribution

### Engineering Visualization

* Static pressure distribution plots
* Dynamic pressure distribution plots
* Total pressure distribution plots
* Pressure coefficient visualization
* Mass flow rate distribution plots

### Design Comparison

Compare baseline and candidate aerodynamic designs:

* Pressure loss comparison
* Velocity gain comparison
* Efficiency comparison
* Pressure ratio comparison
* Dynamic pressure comparison
* Automated performance summaries

### Engineering Reporting

* Automated engineering assessment
* Downloadable performance reports
* Candidate design improvement recommendations

---

## Engineering Principles Implemented

### Dynamic Pressure

q = 1/2 ρV²

Used to evaluate the kinetic energy of the flow.

### Total Pressure

Pt = Ps + q

Used to determine the total energy content of the fluid.

### Mass Flow Rate

ṁ = ρAV

Used to quantify the amount of fluid passing through a flow section.

### Pressure Ratio

PR = Pout / Pin

A fundamental performance metric in turbomachinery and aerodynamic systems.

### Pressure Coefficient

Cp = (P − Pref) / (0.5ρV²)

A standard aerodynamic parameter used to evaluate pressure distributions.

---

## Technology Stack

### Backend

* Python

### Data Processing

* Pandas
* NumPy

### Visualization

* Plotly

### User Interface

* Streamlit

---

## Sample Workflow

1. Upload aerodynamic flow dataset.
2. Compute fluid mechanics metrics.
3. Visualize pressure and flow behavior.
4. Generate engineering assessments.
5. Compare baseline and candidate designs.
6. Export engineering reports.

---

## Example Engineering Insights

The platform can identify:

* High pressure losses
* Inefficient flow behavior
* Velocity improvements
* Pressure ratio degradation
* Candidate design performance gains

Example conclusion:

"Candidate design improves efficiency by 3.86 percentage points while reducing static pressure losses by 1200 Pa, indicating superior aerodynamic performance."

---

## Future Enhancements

* Integration with CFD-generated datasets
* NASA Rotor 37 benchmark support
* OpenFOAM result ingestion
* Isentropic efficiency calculations
* Compressor and turbine map generation
* Multi-stage turbomachinery analysis
* Machine learning-based anomaly detection

---

## Project Motivation

This project was developed to bridge fluid mechanics theory and engineering software development by transforming aerodynamic equations into practical computational tools for turbomachinery performance analysis.

The goal is to demonstrate the application of mechanical and aerospace engineering principles through modern data-driven engineering workflows.

---

## Screenshots

### Dashboard Overview
![Dashboard](images/dashboard.png)

### Flow Analysis
![Flow Analysis](images/flow_analysis.png)

### Design Comparison
![Comparison](images/comparison.png)
