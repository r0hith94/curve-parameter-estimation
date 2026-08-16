Yep da. Since you want to **copy-paste directly into `README.md`**, here's the entire file in one clean block. I also made it a little more professional for the evaluator.

````markdown
# Parametric Curve Parameter Estimation

## 1. Problem Statement

The objective of this project is to estimate the unknown parameters `θ`, `M`, and `X` from a set of `(x, y)` points belonging to a given parametric curve.

The curve is defined as:

\[
x(t)=t\cos(\theta)-e^{M|t|}\sin(0.3t)\sin(\theta)+X
\]

\[
y(t)=42+t\sin(\theta)+e^{M|t|}\sin(0.3t)\cos(\theta)
\]

The parameter constraints provided in the assignment are:

- \(0^\circ < \theta < 50^\circ\)
- \(-0.05 < M < 0.05\)
- \(0 < X < 100\)
- \(6 < t < 60\)

The objective is to find the values of `θ`, `M`, and `X` that minimize the L1 distance between the expected and predicted curve points.

---

## 2. Dataset Availability

The assignment refers to an `xy_data.csv` file containing the points that lie on the curve. However, the original CSV file was not accessible in the provided assignment material.

Therefore, a synthetic dataset was generated using the exact mathematical equation and valid parameter values.

The synthetic dataset is used to validate the parameter-estimation methodology.

The solver has been designed so that the synthetic dataset can later be replaced with the original `xy_data.csv` without changing the core optimization approach.

---

## 3. Synthetic Dataset

For validation, the following parameters were used to generate the synthetic dataset:

\[
\theta = 32^\circ
\]

\[
M = 0.018
\]

\[
X = 35
\]

The parameter `t` was uniformly sampled between 6 and 60.

A total of 500 points were generated.

The dataset generation code is available in:

```text
src/generate_data.py
````

The generated dataset is stored in:

```text
data/synthetic_data.csv
```

---

## 4. Mathematical Approach

Directly estimating the parameters is challenging because `t` is also associated with every point.

However, the structure of the equations allows a coordinate transformation that simplifies the problem.

The original equations are:

[
x-X=t\cos(\theta)-e^{Mt}\sin(0.3t)\sin(\theta)
]

[
y-42=t\sin(\theta)+e^{Mt}\sin(0.3t)\cos(\theta)
]

Since the allowed range is (6<t<60), `t` is always positive. Therefore:

[
|t|=t
]

Now consider the following transformed coordinate:

[
u=(x-X)\cos(\theta)+(y-42)\sin(\theta)
]

Substituting the original equations gives:

[
u=t
]

Therefore, for a candidate value of `θ` and `X`, `t` can be directly estimated as:

[
t=(x-X)\cos(\theta)+(y-42)\sin(\theta)
]

This is useful because we do not need to independently optimize a separate `t` value for every point.

---

## 5. Perpendicular Coordinate

A second transformed coordinate is:

[
v=-(x-X)\sin(\theta)+(y-42)\cos(\theta)
]

Using the original equations:

[
v=e^{Mt}\sin(0.3t)
]

Therefore, the transformed coordinates satisfy:

[
v\approx e^{Mt}\sin(0.3t)
]

This transformation separates the motion along the curve from the oscillating component.

---

## 6. Parameter Estimation

The three global parameters being estimated are:

```text
θ
M
X
```

For every candidate set of parameters:

1. Estimate `t` using the coordinate transformation.
2. Verify that the estimated `t` values satisfy the assignment constraint (6<t<60).
3. Generate the predicted `(x,y)` points using the original parametric equations.
4. Calculate the L1 distance between observed and predicted points.
5. Search for the parameter combination that minimizes this error.

---

## 7. L1 Objective Function

The assignment evaluates the distance between the expected and predicted curve using L1 distance.

The objective function used is:

[
L =
\sum_i
\left(
|x_i-\hat{x_i}|
+
|y_i-\hat{y_i}|
\right)
]

where:

* (x_i,y_i) are the observed points.
* (\hat{x_i},\hat{y_i}) are the predicted points.

A smaller L1 value indicates a better fit.

---

## 8. Optimization Method

The optimization problem contains an oscillatory term:

[
\sin(0.3t)
]

and therefore the objective function can contain multiple local minima.

To reduce the possibility of getting trapped in a local minimum, the project uses:

### Differential Evolution

SciPy's `differential_evolution` algorithm is first used as a global optimization method.

The search is restricted to the assignment's parameter ranges:

```text
0 < θ < 50
-0.05 < M < 0.05
0 < X < 100
```

### Nelder-Mead Refinement

After obtaining a good solution from differential evolution, the result is further refined using the Nelder-Mead optimization method.

This two-stage process provides both global exploration and local refinement.

---

## 9. Complete Workflow

The complete parameter-estimation workflow is:

```text
                 Input XY Data
                       |
                       v
             Candidate θ, M, X
                       |
                       v
              Estimate parameter t
                       |
                       v
              Check 6 < t < 60
                       |
                       v
             Generate predicted X,Y
                       |
                       v
                Calculate L1 Error
                       |
                       v
                  Optimization
                       |
                       v
              Best θ, M, X values
                       |
                       v
             Plot predicted curve
```

---

## 10. Results

The synthetic dataset was generated using:

```text
Theta = 32°
M     = 0.018
X     = 35
```

The parameter-estimation algorithm successfully recovers values close to the parameters used to generate the synthetic dataset.

The estimated parameters are automatically written to:

```text
results/parameters.txt
```

The fitted curve visualization is saved to:

```text
results/curve_fit.png
```

The near-overlap between the observed and predicted curves demonstrates that the optimization approach is able to recover the parameters from the generated data.

---

## 11. Project Structure

```text
curve-parameter-estimation/
│
├── data/
│   └── synthetic_data.csv
│
├── src/
│   ├── generate_data.py
│   └── solve.py
│
├── results/
│   ├── curve_fit.png
│   └── parameters.txt
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 12. Technologies Used

* Python
* NumPy
* Pandas
* SciPy
* Matplotlib

---

## 13. Installation

Clone the repository:

```bash
git clone <repository-url>
```

Move into the project directory:

```bash
cd curve-parameter-estimation
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## 14. Running the Project

### Step 1: Generate the synthetic dataset

Run:

```bash
python src/generate_data.py
```

This creates:

```text
data/synthetic_data.csv
```

### Step 2: Run parameter estimation

Run:

```bash
python src/solve.py
```

The program will:

* Load the CSV data.
* Estimate `t`.
* Optimize `θ`, `M`, and `X`.
* Calculate the L1 error.
* Generate the fitted curve.
* Save the estimated parameters.

---

## 15. Output

The estimated parameters are stored in:

```text
results/parameters.txt
```

The curve comparison is stored in:

```text
results/curve_fit.png
```

A typical output format is:

```text
Estimated Parameters
====================
Theta = 32.00000000 degrees
M = 0.01800000
X = 35.00000000
L1 Error = 0.0000000000
```

The exact numerical values may vary slightly depending on optimization precision.

---

## 16. Replacing the Synthetic Dataset

If the original `xy_data.csv` from the assignment becomes available, it can be placed inside the `data` directory.

The solver can then be modified to load the original file instead of:

```text
data/synthetic_data.csv
```

The same mathematical approach and optimization process can then be applied to estimate the actual unknown parameters.

---

## 17. Limitations

The original assignment dataset was not available during development.

Therefore, the numerical results included in this repository correspond to the synthetic dataset generated for algorithm validation and should not be considered the official parameter values for the original assignment dataset.

The main purpose of this implementation is to demonstrate and validate the parameter-estimation methodology.

---

## 18. Future Improvements

Possible improvements include:

* Applying the algorithm to the original assignment dataset.
* Adding support for noisy data.
* Testing multiple optimization algorithms.
* Comparing L1 and L2 error metrics.
* Handling missing or unordered points.
* Adding robustness against outliers.
* Automatically generating a detailed optimization report.

---

## 19. Conclusion

This project demonstrates a mathematical and computational approach for estimating unknown parameters of a nonlinear parametric curve.

The main idea is to use a coordinate transformation to recover the hidden parameter `t`, followed by constrained numerical optimization of `θ`, `M`, and `X`.

The approach was validated using a synthetic dataset generated directly from the assignment's parametric equations. The optimization successfully recovered the parameters used to generate the test data.

Once the original `xy_data.csv` is available, the same implementation can be used to estimate the actual parameters required by the assignment.

```
```
