import numpy as np
import pandas as pd
import os


# ---------------------------------------------------------
# True parameters used ONLY to generate synthetic data
# ---------------------------------------------------------

THETA_DEG = 32.0
M = 0.018
X_OFFSET = 35.0

T_START = 6.0
T_END = 60.0
NUM_POINTS = 500


# ---------------------------------------------------------
# Parametric curve
# ---------------------------------------------------------

def curve(t, theta, m, x_offset):
    """
    Calculate x and y coordinates for the given parameters.
    """

    theta_rad = np.radians(theta)

    exponential_term = np.exp(m * np.abs(t))
    oscillation = np.sin(0.3 * t)

    x = (
        t * np.cos(theta_rad)
        - exponential_term * oscillation * np.sin(theta_rad)
        + x_offset
    )

    y = (
        42
        + t * np.sin(theta_rad)
        + exponential_term * oscillation * np.cos(theta_rad)
    )

    return x, y


# ---------------------------------------------------------
# Generate uniformly sampled t values
# ---------------------------------------------------------

t_values = np.linspace(T_START, T_END, NUM_POINTS)


# ---------------------------------------------------------
# Generate curve points
# ---------------------------------------------------------

x_values, y_values = curve(
    t_values,
    THETA_DEG,
    M,
    X_OFFSET
)


# ---------------------------------------------------------
# Create dataframe
# ---------------------------------------------------------

data = pd.DataFrame({
    "x": x_values,
    "y": y_values
})


# ---------------------------------------------------------
# Save CSV
# ---------------------------------------------------------

output_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "synthetic_data.csv"
)

data.to_csv(output_path, index=False)


print("Synthetic dataset created successfully!")
print(f"Number of points: {NUM_POINTS}")
print(f"True theta: {THETA_DEG} degrees")
print(f"True M: {M}")
print(f"True X: {X_OFFSET}")
print(f"Saved to: {output_path}")