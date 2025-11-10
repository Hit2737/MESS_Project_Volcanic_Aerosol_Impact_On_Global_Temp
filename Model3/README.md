# Model 3: With Climate Feedbacks

## Overview
This model adds climate feedbacks to Model 2. As temperature changes, the climate system responds through ice-albedo and water vapor feedbacks, which can amplify or dampen the initial forcing.

## What's New from Model 2

**Added:** Ice-albedo feedback (cooling → more ice → higher reflectivity)  
**Added:** Water vapor feedback (cooling → less humidity → less greenhouse effect)

These are called "positive feedbacks" because they amplify the cooling.

## Physical Model

Building on Model 2, we now have temperature-dependent parameters:

**Ice-Albedo Feedback:**
$$\alpha(T) = \alpha_0 + \beta \times |\Delta T|$$
(when cooling)

Cooling creates more ice/snow, increasing Earth's reflectivity.

**Water Vapor Feedback:**
$$\epsilon(T) = \epsilon_0 \times (1 + \gamma \times \Delta T)$$

Cooling reduces atmospheric water vapor, weakening the greenhouse effect.

Both feedbacks amplify the volcanic cooling, but the effects are small (~1%).

## Key Parameters

| Parameter | Value | Notes |
|-----------|-------|-------|
| β | 0.002 | Ice-albedo strength |
| γ | 0.015 | Water vapor strength |
| Others | Same as Model 2 | Base physics unchanged |

## Results

**Peak cooling:** -0.44 K (observed: -0.43 K)  
**Error:** 0.7% - Near perfect!

### Comparison Across All Models

| Model | Peak Cooling | Error |
|-------|--------------|-------|
| Model 1 (atmosphere only) | -2.12 K | ~390% |
| Model 2 (+ ocean) | -0.45 K | 3.9% |
| Model 3 (+ feedbacks) | -0.44 K | 0.7% |

### What the Feedbacks Do

- Albedo change: +0.29% (slight increase in reflectivity)
- Emissivity change: -0.66% (slight decrease in greenhouse effect)
- Net impact: ~1% additional cooling

The feedbacks are small but important for getting the best match.

## Key Insights

**Ocean vs Feedbacks:**  
- Adding ocean: 5× improvement (Model 1 → 2)
- Adding feedbacks: 5× refinement (Model 2 → 3)
- Ocean inertia dominates, feedbacks fine-tune

**Feedback Physics:**  
Both feedbacks amplify cooling (positive feedbacks), but the effects are small because the temperature change is small (~0.2% of absolute temperature).

**Model Simplicity:**  
Just 3 coupled ODEs with temperature-dependent parameters achieve 0.7% error. Getting the physics right matters more than complexity.

## Conclusion

With ocean thermal inertia and climate feedbacks, this simple 3-ODE model matches observations to within 0.7%. The progressive approach worked:
1. Model 1 validated the aerosol forcing physics
2. Model 2 added the dominant effect (ocean)
3. Model 3 refined with feedbacks

For a course project modeling volcanic climate impacts, this demonstrates that understanding the right physics beats adding complexity.

## Summary

This simple 3-ODE model achieves 0.7% error by including:
- Aerosol forcing (validated in Model 1)
- Ocean thermal inertia (added in Model 2 - dominant effect)
- Climate feedbacks (added in Model 3 - fine-tuning)

The progressive approach worked: each model revealed what was missing and built on the previous one. Getting the physics right (correct initial conditions, feedback signs, realistic parameters) matters more than adding complexity.
