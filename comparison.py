import numpy as np
import matplotlib.pyplot as plt

# Set professional style
plt.style.use('default')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Left panel: Peak cooling comparison as scatter plot with connecting lines
models = ['Observed', 'Model 1', 'Model 2', 'Model 3']
peaks = [-0.434, -2.12, -0.45, -0.437]
colors = ['#2E2E2E', '#E74C3C', '#3498DB', '#2ECC71']
markers = ['s', 'o', '^', 'D']  # Different markers for each model

# Plot observed as horizontal reference line
ax1.axhline(-0.434, color='#2E2E2E', linestyle='--', alpha=0.7, linewidth=2, 
           label='Observed (-0.434 K)', zorder=1)

# Plot model results as large scatter points
for i, (model, peak, color, marker) in enumerate(zip(models[1:], peaks[1:], colors[1:], markers[1:])):
    ax1.scatter(i+1, peak, s=150, color=color, marker=marker, 
               edgecolor='white', linewidth=2, zorder=3, label=model)
    
    # Add value labels
    ax1.annotate(f'{peak:.3f} K', (i+1, peak), 
                xytext=(10, 0), textcoords='offset points',
                fontweight='bold', fontsize=11, va='center',
                bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

ax1.set_xlim(0.5, 3.5)
ax1.set_ylim(-2.5, 0.1)
ax1.set_xticks([1, 2, 3])
ax1.set_xticklabels(['Model 1', 'Model 2', 'Model 3'])
ax1.set_ylabel('Peak Cooling (K)', fontsize=12, fontweight='bold')
ax1.set_title('Model Performance: Peak Cooling', fontsize=14, fontweight='bold', pad=20)
ax1.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)
ax1.legend(fontsize=10, loc='lower right')

# Right panel: Error reduction as connected scatter plot
errors = [390, 3.9, 0.7]
model_names = ['Model 1', 'Model 2', 'Model 3']
x_pos = np.arange(len(model_names))

# Plot line connecting points
ax2.plot(x_pos, errors, 'o-', linewidth=3, markersize=12, 
         color='#8E44AD', markerfacecolor='#9B59B6', 
         markeredgecolor='white', markeredgewidth=2, alpha=0.8)

# Add shaded area to emphasize improvement
ax2.fill_between(x_pos, errors, alpha=0.2, color='#8E44AD')

# Add value labels on points
for i, (model, error) in enumerate(zip(model_names, errors)):
    ax2.annotate(f'{error}%', (i, error), 
                textcoords='offset points', xytext=(0,20), ha='center',
                fontweight='bold', fontsize=12, 
                bbox=dict(boxstyle='round,pad=0.4', facecolor='#F8F9FA', 
                         edgecolor='#8E44AD', alpha=0.9))

ax2.set_yscale('log')
ax2.set_xticks(x_pos)
ax2.set_xticklabels(model_names)
ax2.set_ylabel('Error vs Observations (%)', fontsize=12, fontweight='bold')
ax2.set_title('Progressive Error Reduction', fontsize=14, fontweight='bold', pad=20)
ax2.grid(True, alpha=0.3, linestyle='-', linewidth=0.5)

# Add improvement annotations
ax2.annotate('25× improvement', xy=(0.5, 50), xytext=(0.5, 200),
            arrowprops=dict(arrowstyle='->', color='#E74C3C', lw=2),
            fontsize=10, ha='center', color='#E74C3C', fontweight='bold')

ax2.annotate('5× improvement', xy=(1.5, 2), xytext=(1.5, 20),
            arrowprops=dict(arrowstyle='->', color='#2ECC71', lw=2),
            fontsize=10, ha='center', color='#2ECC71', fontweight='bold')

# Improve layout
for ax in [ax1, ax2]:
    ax.tick_params(axis='both', labelsize=11)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('model_progression_summary.png', dpi=300, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
plt.close()