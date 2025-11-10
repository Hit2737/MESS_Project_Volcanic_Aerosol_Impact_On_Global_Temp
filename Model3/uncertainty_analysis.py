"""Monte Carlo uncertainty analysis for Model 3

This script perturbs key parameters (tau0, beta_albedo, gamma_wv) and
computes the distribution of peak cooling and RMSE relative to NASA GISTEMP.
Saves summary statistics and a diagnostic plot to Model3/plots/.
"""
import sys
sys.path.append('..')
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from data_loader import load_pinatubo_data
from Model3.model3 import feedbacks_model, T_REF
from plot_style import (COLORS, FONT_SIZES, setup_professional_style, 
                       format_axis, save_professional_plot)

# Load data
pinatubo_time, pinatubo_temp = load_pinatubo_data('../pinatubo_data.csv')

# Base parameters
base = {
    'tau0': 0.10,
    'tau_lifetime': 365,
    'k_exchange': 3e6,
    'beta_albedo': 0.002,
    'gamma_wv': 0.015,
}

# Monte Carlo sampling ranges (±20% around base)
n_runs = 200
rng = np.random.default_rng(42)

tau0_samples = rng.normal(base['tau0'], 0.2*base['tau0'], n_runs)
beta_samples = rng.normal(base['beta_albedo'], 0.2*base['beta_albedo'], n_runs)
gamma_samples = rng.normal(base['gamma_wv'], 0.2*base['gamma_wv'], n_runs)

# Time grid
t_years = 7
t = np.linspace(0, t_years * 365, 2000)
t_years_array = t / 365

# Helper to run model
def run_model(tau0, beta_albedo, gamma_wv):
    initial_T = T_REF + 0.106
    initial = [initial_T, initial_T, tau0]
    sol = odeint(feedbacks_model, initial, t, args=(tau0, base['tau_lifetime'], base['k_exchange'], beta_albedo, gamma_wv))
    T_atm_anomaly = sol[:, 0] - T_REF
    T_interp = np.interp(pinatubo_time, t_years_array, T_atm_anomaly)
    rmse = np.sqrt(np.mean((T_interp - pinatubo_temp)**2))
    peak = T_atm_anomaly.min()
    return peak, rmse, T_atm_anomaly

peaks = np.empty(n_runs)
rmses = np.empty(n_runs)

for i in range(n_runs):
    tau0_i = max(1e-4, tau0_samples[i])
    beta_i = max(0.0, beta_samples[i])
    gamma_i = max(0.0, gamma_samples[i])
    peak, rmse, _ = run_model(tau0_i, beta_i, gamma_i)
    peaks[i] = peak
    rmses[i] = rmse

# Plot distributions with professional styling
setup_professional_style()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Left panel: Peak cooling distribution - violin plot with scatter
# Create violin plot
parts1 = ax1.violinplot([peaks], positions=[1.0], widths=0.8, showmeans=True, showmedians=True)
parts1['bodies'][0].set_facecolor(COLORS['model3'])
parts1['bodies'][0].set_alpha(0.7)
parts1['cmeans'].set_color(COLORS['observed'])
parts1['cmedians'].set_color(COLORS['observed'])
parts1['cbars'].set_color(COLORS['reference'])
parts1['cmins'].set_color(COLORS['reference'])
parts1['cmaxes'].set_color(COLORS['reference'])

# Add scatter points for individual runs
y_scatter = np.random.normal(1.0, 0.05, len(peaks))  # Add small jitter
ax1.scatter(y_scatter, peaks, alpha=0.4, s=30, color=COLORS['model3'], 
           edgecolors='white', linewidth=0.5, zorder=3)

# Add reference lines
ax1.axhline(np.median(peaks), color=COLORS['observed'], linestyle='--', linewidth=2,
           alpha=0.8, label=f'Median: {np.median(peaks):.3f} K')
ax1.axhline(pinatubo_temp.min(), color=COLORS['model1'], linestyle='-', linewidth=2,
           alpha=0.8, label=f'Observed: {pinatubo_temp.min():.3f} K')

ax1.set_xlim(0.2, 1.8)
ax1.set_xticks([1.0])
ax1.set_xticklabels(['Model 3'])
format_axis(ax1, 'Distribution of Peak Cooling', '', 'Peak Cooling (K)')
ax1.legend(fontsize=FONT_SIZES['legend'], framealpha=0.9, loc='upper right')

# Right panel: RMSE distribution - violin plot with scatter
# Create violin plot  
parts2 = ax2.violinplot([rmses], positions=[1.0], widths=0.8, showmeans=True, showmedians=True)
parts2['bodies'][0].set_facecolor(COLORS['model1'])
parts2['bodies'][0].set_alpha(0.7)
parts2['cmeans'].set_color(COLORS['observed'])
parts2['cmedians'].set_color(COLORS['observed'])
parts2['cbars'].set_color(COLORS['reference'])
parts2['cmins'].set_color(COLORS['reference'])
parts2['cmaxes'].set_color(COLORS['reference'])

# Add scatter points for individual runs
y_scatter = np.random.normal(1.0, 0.05, len(rmses))  # Add small jitter
ax2.scatter(y_scatter, rmses, alpha=0.4, s=30, color=COLORS['model1'], 
           edgecolors='white', linewidth=0.5, zorder=3)

# Add reference lines
ax2.axhline(np.median(rmses), color=COLORS['observed'], linestyle='--', linewidth=2,
           alpha=0.8, label=f'Median: {np.median(rmses):.3f} K')

ax2.set_xlim(0.2, 1.8)
ax2.set_xticks([1.0])
ax2.set_xticklabels(['Model 3'])
format_axis(ax2, 'Distribution of RMSE', '', 'RMSE (K)')
ax2.legend(fontsize=FONT_SIZES['legend'], framealpha=0.9, loc='upper right')

plt.tight_layout()
save_professional_plot(fig, 'plots/uncertainty_distributions.png')
plt.close()

def main(n_runs_override=None):
    global n_runs, tau0_samples, beta_samples, gamma_samples, peaks, rmses
    if n_runs_override is not None:
        n = int(n_runs_override)
    else:
        n = n_runs

    # Resample if using a different run count
    tau0_samples = rng.normal(base['tau0'], 0.2*base['tau0'], n)
    beta_samples = rng.normal(base['beta_albedo'], 0.2*base['beta_albedo'], n)
    gamma_samples = rng.normal(base['gamma_wv'], 0.2*base['gamma_wv'], n)

    peaks = np.empty(n)
    rmses = np.empty(n)

    for i in range(n):
        tau0_i = max(1e-4, tau0_samples[i])
        beta_i = max(0.0, beta_samples[i])
        gamma_i = max(0.0, gamma_samples[i])
        peak, rmse, _ = run_model(tau0_i, beta_i, gamma_i)
        peaks[i] = peak
        rmses[i] = rmse

    # Save summary
    np.savez('plots/uncertainty_summary.npz', peaks=peaks, rmses=rmses,
             tau0_samples=tau0_samples, beta_samples=beta_samples, gamma_samples=gamma_samples)

    # Plot distributions with professional styling
    setup_professional_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Left panel: Peak cooling distribution - violin plot
    parts1 = ax1.violinplot([peaks], positions=[1.0], widths=0.8, showmeans=True, showmedians=True)
    parts1['bodies'][0].set_facecolor(COLORS['model3'])
    parts1['bodies'][0].set_alpha(0.7)
    parts1['cmeans'].set_color(COLORS['observed'])
    parts1['cmedians'].set_color(COLORS['observed'])
    
    # Add scatter points
    y_scatter = np.random.normal(1.0, 0.05, len(peaks))
    ax1.scatter(y_scatter, peaks, alpha=1, s=30, color=COLORS['model3'], 
               edgecolors='white', linewidth=0.5)
    
    ax1.axhline(np.median(peaks), color=COLORS['observed'], linestyle='--', linewidth=2,
               label=f'Median: {np.median(peaks):.3f} K')
    ax1.set_xlim(0.2, 1.8)
    ax1.set_xticks([1.0])
    ax1.set_xticklabels(['Model 3'])
    format_axis(ax1, 'Distribution of Peak Cooling', '', 'Peak Cooling (K)')
    ax1.legend()

    # Right panel: RMSE distribution - violin plot
    parts2 = ax2.violinplot([rmses], positions=[1.0], widths=0.8, showmeans=True, showmedians=True)
    parts2['bodies'][0].set_facecolor(COLORS['model1'])
    parts2['bodies'][0].set_alpha(0.7)
    parts2['cmeans'].set_color(COLORS['observed'])
    parts2['cmedians'].set_color(COLORS['observed'])
    
    # Add scatter points
    y_scatter = np.random.normal(1.0, 0.05, len(rmses))
    ax2.scatter(y_scatter, rmses, alpha=1, s=30, color=COLORS['model1'], 
               edgecolors='white', linewidth=0.5)
    
    ax2.axhline(np.median(rmses), color=COLORS['observed'], linestyle='--', linewidth=2,
               label=f'Median: {np.median(rmses):.3f} K')
    ax2.set_xlim(0.2, 1.8)
    ax2.set_xticks([1.0])
    ax2.set_xticklabels(['Model 3'])
    format_axis(ax2, 'Distribution of RMSE', '', 'RMSE (K)')
    ax2.legend()
    
    plt.tight_layout()
    save_professional_plot(fig, 'plots/uncertainty_distributions.png')
    plt.close()

    print('Results saved in Model3/plots/')


if __name__ == '__main__':
    main()
