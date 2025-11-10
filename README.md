# Volcanic Aerosol Impact on Global Temperature

## Introduction
This project investigates the global temperature response to volcanic aerosols using the 1991 Mt. Pinatubo eruption as a case study. We build progressively complex energy-balance models to quantify how aerosol forcing, ocean thermal inertia, and simple climate feedbacks (ice-albedo and water vapor) affect global mean temperature.

## Objectives
- Reproduce the observed global cooling after Mt. Pinatubo using simple physics-based models.
- Understand the roles of aerosol forcing, ocean heat capacity, and climate feedbacks.
- Quantify model agreement with NASA GISTEMP observations and perform uncertainty analysis.

## Data
- `pinatubo_data.csv`: NASA GISTEMP monthly global surface temperature anomalies for June 1991 — 7 years after eruption.

## Models
- `Model1/` — Atmosphere-only energy balance model (aerosol forcing only).
- `Model2/` — Atmosphere + mixed-layer ocean coupling.
- `Model3/` — Atmosphere + ocean + temperature-dependent feedbacks (ice-albedo and water vapor).

## Methods Summary
- ODEs solved with `scipy.integrate.odeint`.
- Aerosol forcing modeled as: $F_{aero} = \tau(t) \frac{S_0(1-\alpha)}{4}$ with exponential decay of optical depth.
- Linearized radiative damping: $\lambda(T) = 4\epsilon(T)\sigma T_{ref}^3$, where water vapor feedback modifies emissivity.
- Ice-albedo feedback parameterized as $\alpha(T) = \alpha_0 + \beta|\Delta T|$.

## Key Results
- Model 1 peak cooling: ~-2.12 K (overestimate — validates aerosol forcing magnitude)
- Model 2 peak cooling: ~-0.45 K (3.9% error vs observations)
- Model 3 peak cooling: ~-0.437 K (0.7% error — best match)

## Uncertainty Analysis
The project includes Monte Carlo uncertainty analysis for Model 3 to assess parameter sensitivity:

### Methodology
- Perturbs key parameters: τ₀ (initial aerosol optical depth), β (ice-albedo feedback), γ (water vapor feedback)
- Each parameter varied ±20% around base values using normal distributions
- Default: 200 Monte Carlo runs with different parameter combinations
- Computes distributions of peak cooling and RMSE vs observations

### Running Uncertainty Analysis
From the project root:
```bash
cd Model3 && python uncertainty_analysis.py
```
This generates:
- `Model3/plots/uncertainty_summary.npz`: Raw results (peak cooling, RMSE, parameter samples)
- `Model3/plots/uncertainty_distributions.png`: Histograms of peak cooling and RMSE distributions

### Base Parameters
- τ₀ = 0.10 (initial aerosol optical depth)
- β = 0.002 (ice-albedo feedback strength)  
- γ = 0.015 (water vapor feedback strength)
- k_exchange = 3×10⁶ W/m²/K (atmosphere-ocean heat exchange)
- τ_lifetime = 365 days (aerosol e-folding time)

## How to run
From the project root (requires Python 3.8+ and packages in `requirements.txt`):

```bash
python Model3/model3.py    # or open and run Model3/model3.ipynb
python Model2/model2.py
python Model1/model1.py
```

## Dependencies
- numpy
- scipy
- matplotlib

## Limitations and Further Work
- This is a highly idealized global-mean model — it omits spatial heterogeneity and stratospheric processes.
- Feedback parameterizations are simplified; full GCMs use more complex physics.

## References
- NASA GISTEMP dataset
- Literature on volcanic forcing and climate feedbacks
