"""
Model 1: Simple Atmosphere-Only Energy Balance Model
Volcanic Aerosol Impact on Global Temperature
"""
import sys
import os
sys.path.append('..')
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from data_loader import load_pinatubo_data
from plot_style import setup_professional_style, format_axis, add_rmse_box, add_stats_panel, save_professional_plot, COLORS

# Physical Constants
S0 = 1361          # Solar constant (W/m²)
ALPHA = 0.3        # Earth's albedo
EPSILON = 0.612    # Emissivity
SIGMA = 5.67e-8    # Stefan-Boltzmann constant (W/m²/K⁴)
T_REF = 288        # Reference temperature (K)
C_ATM = 1e8        # Atmospheric heat capacity (J/m²/K)
SECONDS_PER_DAY = 86400

def simple_atmosphere_model(state, t, tau0, tau_lifetime):
    """Simple atmosphere-only energy balance"""
    T, tau = state
    
    dtau_dt = -tau / tau_lifetime
    F_aerosol = tau * S0 * (1 - ALPHA) / 4
    lambda_climate = 4 * EPSILON * SIGMA * T_REF**3
    dT_dt = (-(lambda_climate * (T - T_REF)) - F_aerosol) * SECONDS_PER_DAY / C_ATM
    
    return [dT_dt, dtau_dt]

def run_model():
    """Run Model 1 simulation"""
    
    tau0 = 0.10
    tau_lifetime = 365
    t_years = 7
    
    # Time array
    t = np.linspace(0, t_years * 365, 2000)
    
    # Initial conditions (match actual pre-eruption temperature)
    # June 1991 actual temperature anomaly was +0.106 K
    T_initial = T_REF + 0.106
    initial = [T_initial, tau0]
    
    # Solve ODEs
    solution = odeint(simple_atmosphere_model, initial, t, args=(tau0, tau_lifetime))
    T_model = solution[:, 0]
    tau_model = solution[:, 1]
    
    # Convert to anomalies
    T_anomaly = T_model - T_REF
    t_years_array = t / 365
    
    return t_years_array, T_anomaly, tau_model

def plot_results(t_model, T_model, tau_model, pinatubo_time, pinatubo_temp):
    """Create professional plots for Model 1"""
    
    # Set up professional style
    setup_professional_style()
    
    fig = plt.figure(figsize=(15, 12))
    gs = fig.add_gridspec(2, 2, hspace=0.35, wspace=0.3)
    fig.suptitle('Model 1: Simple Atmosphere-Only Energy Balance', 
                 fontsize=16, fontweight='bold', y=0.96)
    
    # Panel 1: Temperature Response
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(t_model, T_model, color=COLORS['model1'], linewidth=3, 
            label='Model 1', alpha=0.9)
    ax1.scatter(pinatubo_time, pinatubo_temp, color=COLORS['observed'], s=80, 
               zorder=5, label='NASA GISTEMP', marker='o', 
               edgecolor='white', linewidth=2)
    ax1.axhline(y=0, color=COLORS['reference'], linestyle='--', alpha=0.7, linewidth=1.5)
    
    format_axis(ax1, 'Temperature Response', 'Time since eruption (years)', 
                'Temperature Anomaly (K)')
    ax1.legend(fontsize=10, framealpha=0.9)
    
    # Add RMSE
    T_interp = np.interp(pinatubo_time, t_model, T_model)
    rmse = np.sqrt(np.mean((T_interp - pinatubo_temp)**2))
    add_rmse_box(ax1, rmse, 'lower left')
    
    # Panel 2: Aerosol Optical Depth Decay
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.plot(t_model, tau_model, color=COLORS['aerosol'], linewidth=3, alpha=0.9)
    ax2.axhline(y=tau_model[0]/np.e, color=COLORS['model1'], linestyle='--', 
               alpha=0.7, linewidth=2, label='e-folding: 365 days')
    
    format_axis(ax2, 'Aerosol Optical Depth Decay', 'Time since eruption (years)', 
                'Aerosol Optical Depth (τ)')
    ax2.legend(fontsize=10, framealpha=0.9)
    
    # Panel 3: Model vs Observations with shading
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.fill_between(t_model, T_model, 0, alpha=0.3, color=COLORS['model1'], 
                   label='Model cooling')
    ax3.plot(t_model, T_model, color=COLORS['model1'], linewidth=3, 
            alpha=0.9, label='Model 1')
    ax3.scatter(pinatubo_time, pinatubo_temp, color=COLORS['observed'], s=80, 
               zorder=5, label='Observed', marker='o', 
               edgecolor='white', linewidth=2)
    ax3.axhline(y=0, color=COLORS['reference'], linestyle='--', alpha=0.7, linewidth=1.5)
    
    format_axis(ax3, 'Model vs Observations', 'Time since eruption (years)', 
                'Temperature Anomaly (K)')
    ax3.legend(fontsize=10, framealpha=0.9)
    
    # Panel 4: Statistics
    ax4 = fig.add_subplot(gs[1, 1])
    peak_model = T_model.min()
    peak_obs = pinatubo_temp.min()
    
    features = [
        '✓ Captures aerosol forcing physics',
        '✓ Exponential decay validated', 
        '✓ Fast response dynamics',
        '✗ Overestimates magnitude (~5×)',
        '✗ Missing ocean thermal inertia',
        '',
        'INSIGHT:',
        'Need ocean buffering to match',
        'observed response magnitude'
    ]
    
    add_stats_panel(ax4, '1', peak_model, peak_obs, rmse, features)
    
    plt.tight_layout()
    return fig

def main():
    """Main execution"""
    print("="*70)
    print("MODEL 1: SIMPLE ATMOSPHERE-ONLY")
    print("="*70)
    
    pinatubo_time, pinatubo_temp = load_pinatubo_data('../pinatubo_data.csv')
    
    print("\nRunning model...")
    t_model, T_model, tau_model = run_model()
    
    print("\nResults:")
    print(f"  Peak cooling: {T_model.min():.3f} K")
    print(f"  Observed:     {pinatubo_temp.min():.3f} K")
    print(f"  Overestimate: {abs(T_model.min()/pinatubo_temp.min()):.1f}x")
    
    print("\nGenerating plots...")
    fig = plot_results(t_model, T_model, tau_model, pinatubo_time, pinatubo_temp)
    
    os.makedirs('plots', exist_ok=True)
    fig.savefig('plots/model1_results.png', dpi=300, bbox_inches='tight')
    print("  Saved: plots/model1_results.png")

if __name__ == "__main__":
    main()
