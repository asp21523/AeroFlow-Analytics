import pandas as pd


def calculate_metrics(df):
    # Reference values from inlet
    inlet_static_pressure = df["StaticPressure"].iloc[0]
    outlet_static_pressure = df["StaticPressure"].iloc[-1]

    inlet_velocity = df["Velocity"].iloc[0]
    outlet_velocity = df["Velocity"].iloc[-1]

    reference_density = df["Density"].iloc[0]
    reference_area = df["Area"].iloc[0]

    # Basic performance metrics
    pressure_drop = inlet_static_pressure - outlet_static_pressure
    velocity_gain = outlet_velocity - inlet_velocity
    pressure_ratio = outlet_static_pressure / inlet_static_pressure

    # Fluid mechanics calculations
    df["DynamicPressure"] = 0.5 * df["Density"] * df["Velocity"] ** 2

    df["TotalPressure"] = (
        df["StaticPressure"] + df["DynamicPressure"]
    )

    df["MassFlowRate"] = (
        df["Density"] * df["Area"] * df["Velocity"]
    )

    df["PressureCoefficient"] = (
        (df["StaticPressure"] - inlet_static_pressure)
        / (0.5 * reference_density * inlet_velocity ** 2)
    )

    # Simplified efficiency-style metric
    efficiency = (
        velocity_gain / outlet_velocity
    ) * 100

    return {
        "Pressure Drop": round(pressure_drop, 2),
        "Velocity Gain": round(velocity_gain, 2),
        "Efficiency": round(efficiency, 2),
        "Pressure Ratio": round(pressure_ratio, 4),
        "Inlet Mass Flow Rate": round(df["MassFlowRate"].iloc[0], 4),
        "Outlet Mass Flow Rate": round(df["MassFlowRate"].iloc[-1], 4),
        "Max Dynamic Pressure": round(df["DynamicPressure"].max(), 2),
        "Min Total Pressure": round(df["TotalPressure"].min(), 2),
        "Updated DataFrame": df
    }
