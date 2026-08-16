import numpy as np
import pandas as pd
import os

from scipy.optimize import differential_evolution, minimize
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# Assignment parameter ranges
# ---------------------------------------------------------

THETA_MIN = 0.000001
THETA_MAX = 49.999999

M_MIN = -0.049999
M_MAX = 0.049999

X_MIN = 0.000001
X_MAX = 99.999999

T_MIN = 6.0
T_MAX = 60.0


# ---------------------------------------------------------
# Load dataset
# ---------------------------------------------------------

DATA_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "synthetic_data.csv"
)

data = pd.read_csv(DATA_PATH)

x_data = data["x"].values
y_data = data["y"].values


# ---------------------------------------------------------
# Parametric curve
# ---------------------------------------------------------

def curve(t, theta, m, x_offset):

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
# Estimate t from observed x,y
# ---------------------------------------------------------

def estimate_t(x, y, theta, x_offset):

    theta_rad = np.radians(theta)

    t = (
        (x - x_offset) * np.cos(theta_rad)
        + (y - 42) * np.sin(theta_rad)
    )

    return t


# ---------------------------------------------------------
# L1 objective function
# ---------------------------------------------------------

def objective(params):

    theta, m, x_offset = params

    # Estimate t for every observed point
    t_estimated = estimate_t(
        x_data,
        y_data,
        theta,
        x_offset
    )

    # t must satisfy the assignment range
    if np.any(t_estimated < T_MIN) or np.any(t_estimated > T_MAX):
        return 1e10

    # Generate predicted points
    x_predicted, y_predicted = curve(
        t_estimated,
        theta,
        m,
        x_offset
    )

    # L1 distance
    error = (
        np.abs(x_data - x_predicted)
        + np.abs(y_data - y_predicted)
    )

    return np.sum(error)


# ---------------------------------------------------------
# Parameter bounds
# ---------------------------------------------------------

bounds = [
    (THETA_MIN, THETA_MAX),
    (M_MIN, M_MAX),
    (X_MIN, X_MAX)
]


# ---------------------------------------------------------
# Global optimization
# ---------------------------------------------------------

print("Starting optimization...")
print("Please wait...")


result = differential_evolution(
    objective,
    bounds,
    strategy="best1bin",
    maxiter=1000,
    popsize=20,
    tol=1e-8,
    polish=True,
    seed=42
)


# ---------------------------------------------------------
# Local refinement
# ---------------------------------------------------------

refined_result = minimize(
    objective,
    result.x,
    method="Nelder-Mead",
    options={
        "maxiter": 5000,
        "xatol": 1e-10,
        "fatol": 1e-10
    }
)


# ---------------------------------------------------------
# Final parameters
# ---------------------------------------------------------

theta_estimated = refined_result.x[0]
m_estimated = refined_result.x[1]
x_estimated = refined_result.x[2]

final_error = objective(refined_result.x)


# ---------------------------------------------------------
# Print results
# ---------------------------------------------------------

print("\n====================================")
print("PARAMETER ESTIMATION RESULTS")
print("====================================")

print(f"Theta = {theta_estimated:.8f} degrees")
print(f"M     = {m_estimated:.8f}")
print(f"X     = {x_estimated:.8f}")

print("------------------------------------")
print(f"L1 Error = {final_error:.10f}")
print("====================================")


# ---------------------------------------------------------
# Generate predicted curve
# ---------------------------------------------------------

t_predicted = np.linspace(
    T_MIN,
    T_MAX,
    len(x_data)
)

x_predicted, y_predicted = curve(
    t_predicted,
    theta_estimated,
    m_estimated,
    x_estimated
)


# ---------------------------------------------------------
# Plot observed vs predicted curve
# ---------------------------------------------------------

plt.figure(figsize=(10, 7))

plt.scatter(
    x_data,
    y_data,
    s=10,
    label="Observed Data"
)

plt.plot(
    x_predicted,
    y_predicted,
    linewidth=2,
    label="Predicted Curve"
)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Observed vs Predicted Parametric Curve")
plt.legend()
plt.grid(True)

plot_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "results",
    "curve_fit.png"
)

plt.savefig(plot_path, dpi=300, bbox_inches="tight")

plt.show()


print(f"\nPlot saved to: {plot_path}")


# ---------------------------------------------------------
# Save estimated parameters
# ---------------------------------------------------------

result_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "results",
    "parameters.txt"
)

with open(result_path, "w") as file:

    file.write("Estimated Parameters\n")
    file.write("====================\n")

    file.write(
        f"Theta = {theta_estimated:.8f} degrees\n"
    )

    file.write(
        f"M = {m_estimated:.8f}\n"
    )

    file.write(
        f"X = {x_estimated:.8f}\n"
    )

    file.write(
        f"L1 Error = {final_error:.10f}\n"
    )


print(f"Results saved to: {result_path}")