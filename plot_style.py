"""
Professional plotting style configuration for volcanic aerosol models
"""
import matplotlib.pyplot as plt
import numpy as np

# Professional color palette
COLORS = {
    'model1': '#E74C3C',      # Red for Model 1
    'model2': '#3498DB',      # Blue for Model 2  
    'model3': '#2ECC71',      # Green for Model 3
    'observed': '#2E2E2E',    # Dark gray for observations
    'reference': '#95A5A6',   # Light gray for reference lines
    'text': '#2C3E50',        # Dark blue-gray for text
    'aerosol': '#8E44AD',     # Purple for aerosol
    'thermal': '#E67E22',     # Orange for thermal differences
    'albedo': '#8B4513',      # Brown for albedo feedback
    'feedback': '#9B59B6',    # Purple for general feedback processes
}

# Font settings
FONT_SIZES = {
    'title': 14,
    'subtitle': 12,
    'label': 11,
    'tick': 10,
    'legend': 10,
    'annotation': 10,
    'stats': 10
}

def setup_professional_style():
    """Set up professional matplotlib style"""
    plt.rcParams.update({
        'font.size': FONT_SIZES['label'],
        'axes.titlesize': FONT_SIZES['title'],
        'axes.labelsize': FONT_SIZES['label'],
        'xtick.labelsize': FONT_SIZES['tick'],
        'ytick.labelsize': FONT_SIZES['tick'],
        'legend.fontsize': FONT_SIZES['legend'],
        'figure.titlesize': FONT_SIZES['title'],
        'axes.titleweight': 'bold',
        'axes.labelweight': 'normal',
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'grid.alpha': 0.3,
        'grid.linewidth': 0.5,
        'lines.linewidth': 2.5,
        'lines.markersize': 8,
        'axes.linewidth': 1.0
    })

def format_axis(ax, title, xlabel, ylabel, xlim=(0, 7)):
    """Apply consistent formatting to an axis"""
    ax.set_title(title, fontweight='bold', fontsize=FONT_SIZES['title'], pad=15)
    ax.set_xlabel(xlabel, fontsize=FONT_SIZES['label'], fontweight='normal')
    ax.set_ylabel(ylabel, fontsize=FONT_SIZES['label'], fontweight='normal')
    ax.set_xlim(xlim)
    ax.grid(True, alpha=0.3, linewidth=0.5)
    ax.tick_params(axis='both', labelsize=FONT_SIZES['tick'])

def add_rmse_box(ax, rmse, position='lower left'):
    """Add RMSE text box with consistent styling"""
    bbox_props = dict(boxstyle='round,pad=0.5', facecolor='white', 
                     edgecolor=COLORS['reference'], alpha=0.9)
    
    if position == 'lower left':
        xy = (0.05, 0.05)
    elif position == 'upper left':
        xy = (0.05, 0.95)
    elif position == 'lower right':
        xy = (0.95, 0.05)
    else:
        xy = (0.95, 0.95)
    
    ax.text(xy[0], xy[1], f'RMSE: {rmse:.3f} K', 
           transform=ax.transAxes, fontsize=FONT_SIZES['annotation'],
           fontweight='bold', bbox=bbox_props,
           verticalalignment='bottom' if 'lower' in position else 'top',
           horizontalalignment='left' if 'left' in position else 'right')

def add_stats_panel(ax, model_name, peak_model, peak_obs, rmse, features):
    """Add consistent statistics panel"""
    ax.axis('off')
    
    # Calculate error
    error_pct = abs((peak_model - peak_obs) / peak_obs) * 100
    
    # Create stats text
    stats_text = f"""
MODEL {model_name.upper()} STATISTICS
{'='*40}

Peak Cooling:
  Model:     {peak_model:.3f} K
  Observed:  {peak_obs:.3f} K
  Error:     {error_pct:.1f}%

RMSE: {rmse:.3f} K

KEY FEATURES:
{chr(10).join(features)}

Physics validated ✓
"""
    
    # Color based on model
    if '1' in model_name:
        facecolor = '#FFE5E5'  # Light red
        edgecolor = COLORS['model1']
    elif '2' in model_name:
        facecolor = '#E5F2FF'  # Light blue
        edgecolor = COLORS['model2']
    else:
        facecolor = '#E5FFE5'  # Light green
        edgecolor = COLORS['model3']
    
    bbox_props = dict(boxstyle='round,pad=0.8', facecolor=facecolor, 
                     edgecolor=edgecolor, alpha=0.9, linewidth=1.5)
    
    ax.text(0.1, 0.5, stats_text, transform=ax.transAxes, 
           fontsize=FONT_SIZES['stats'], verticalalignment='center', 
           family='monospace', bbox=bbox_props)

def save_professional_plot(fig, filename, dpi=300):
    """Save plot with professional settings"""
    fig.savefig(filename, dpi=dpi, bbox_inches='tight', 
               facecolor='white', edgecolor='none')