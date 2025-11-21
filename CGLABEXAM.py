"""
India Health Index Visualization (2011-2025)
Clean, Professional & Well-Organized Design
Data Sources: NITI Aayog, World Bank, UNICEF, MoHFW
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.gridspec as gridspec
import warnings
warnings.filterwarnings('ignore')

plt.style.use('seaborn-v0_8-whitegrid')

# ============================================================================
# DATA (2011-2025)
# ============================================================================
years = np.array([2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025])
health_index = np.array([45.2, 47.1, 49.3, 51.6, 54.2, 56.8, 59.3, 61.8, 64.5, 62.1, 63.4, 66.9, 69.7, 72.4, 75.1])
infant_mortality = np.array([44.0, 42.0, 40.0, 39.0, 37.9, 34.0, 33.0, 32.0, 30.0, 28.3, 27.7, 26.8, 25.6, 24.9, 23.8])
life_expectancy = np.array([66.8, 67.2, 67.6, 68.0, 68.3, 68.7, 69.1, 69.4, 69.7, 69.5, 69.8, 70.2, 70.7, 71.3, 71.8])
vaccination_coverage = np.array([61.0, 63.5, 66.0, 68.5, 71.0, 73.5, 76.0, 78.5, 81.0, 78.2, 79.8, 83.5, 86.2, 89.5, 94.0])
healthcare_access = np.array([48.5, 51.2, 53.8, 56.5, 59.1, 62.0, 65.2, 68.3, 71.5, 69.8, 71.2, 74.8, 77.9, 81.3, 84.6])

states = ['Uttar Pradesh', 'Madhya Pradesh', 'Odisha', 'Rajasthan', 'Haryana', 
          'Andhra Pradesh', 'Karnataka', 'Maharashtra', 'Gujarat', 'Punjab', 
          'Tamil Nadu', 'Kerala']
state_scores = np.array([51.1, 58.3, 60.5, 61.8, 64.8, 65.4, 68.2, 69.5, 70.8, 73.1, 76.4, 82.6])

# Color scheme
cmap_health = LinearSegmentedColormap.from_list('health', 
    ['#E74C3C', '#F39C12', '#FFD93D', '#6BCB77', '#4D96FF'], N=256)

# ============================================================================
# FIGURE 1: MAIN DASHBOARD - CLEAN & SPACIOUS
# ============================================================================
print("\n" + "="*80)
print("📊 Generating Main Dashboard...")
print("="*80)

fig1 = plt.figure(figsize=(20, 12), facecolor='white')

# Clean title without clutter
fig1.text(0.5, 0.98, 'India Health Index Dashboard (2011-2025)', 
         fontsize=24, fontweight='bold', ha='center', va='top', color='#2C3E50')
fig1.text(0.5, 0.955, 'Sources: NITI Aayog  •  World Bank  •  UNICEF  •  Ministry of Health', 
         fontsize=12, ha='center', va='top', color='#7F8C8D', style='italic')

gs = gridspec.GridSpec(2, 2, figure=fig1, hspace=0.35, wspace=0.25,
                       left=0.08, right=0.95, top=0.92, bottom=0.06)

# ============================================================================
# PLOT 1: MAIN TREND LINE - TOP LEFT
# ============================================================================
ax1 = fig1.add_subplot(gs[0, 0])
ax1.set_facecolor('#FAFBFC')

# Gradient line
for i in range(len(years)-1):
    color = cmap_health(i / len(years))
    ax1.plot(years[i:i+2], health_index[i:i+2], '-', 
             color=color, linewidth=4, zorder=2, alpha=0.9)

# Points
ax1.scatter(years, health_index, s=200, c=health_index, cmap=cmap_health,
           edgecolors='white', linewidths=2.5, zorder=3, vmin=40, vmax=80)
ax1.fill_between(years, health_index, alpha=0.15, color='#3498DB', zorder=1)

# Milestones
ax1.annotate('Ayushman\nBharat', xy=(2018, 61.8), xytext=(2016, 68),
            fontsize=10, fontweight='bold', color='#E74C3C',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                     edgecolor='#E74C3C', linewidth=2),
            arrowprops=dict(arrowstyle='->', color='#E74C3C', lw=2))

ax1.annotate('COVID-19', xy=(2020, 62.1), xytext=(2021.5, 56),
            fontsize=10, fontweight='bold', color='#9B59B6',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='white', 
                     edgecolor='#9B59B6', linewidth=2),
            arrowprops=dict(arrowstyle='->', color='#9B59B6', lw=2))

# Styling
ax1.set_xlabel('Year', fontsize=13, fontweight='bold', color='#34495E')
ax1.set_ylabel('Health Index Score', fontsize=13, fontweight='bold', color='#34495E')
ax1.set_title('Overall Health Index Evolution', fontsize=15, fontweight='bold', 
             color='#2C3E50', pad=12)
ax1.grid(True, alpha=0.2, linestyle='-', linewidth=1)
ax1.set_ylim(42, 80)

# Stats box
improvement = ((health_index[-1] - health_index[0]) / health_index[0]) * 100
ax1.text(0.97, 0.95, f'Improvement\n+{improvement:.1f}%', 
         transform=ax1.transAxes, fontsize=11, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='#D5F4E6', 
                  edgecolor='#27AE60', linewidth=2),
         color='#27AE60', ha='right', va='top')

# ============================================================================
# PLOT 2: STATE RANKINGS - TOP RIGHT
# ============================================================================
ax2 = fig1.add_subplot(gs[0, 1])
ax2.set_facecolor('#FAFBFC')

y_pos = np.arange(len(states))
colors = cmap_health(state_scores / 100)

bars = ax2.barh(y_pos, state_scores, height=0.65, color=colors, 
               edgecolor='white', linewidth=2, alpha=0.9)

# Labels
for i, (bar, score) in enumerate(zip(bars, state_scores)):
    ax2.text(score + 1, i, f'{score:.1f}', va='center',
            fontweight='bold', fontsize=10, color='#2C3E50')
    
    # Icons
    if score >= 75:
        icon = '⭐'
    elif score >= 65:
        icon = '✓'
    else:
        icon = '○'
    ax2.text(2, i, icon, va='center', fontsize=11)

# National average
nat_avg = np.mean(state_scores)
ax2.axvline(x=nat_avg, color='#3498DB', linestyle='-', linewidth=2.5, alpha=0.7)
ax2.text(nat_avg, len(states)+0.5, f'Avg: {nat_avg:.1f}', 
        fontsize=9, fontweight='bold', color='#3498DB', ha='center')

ax2.set_yticks(y_pos)
ax2.set_yticklabels(states, fontsize=10)
ax2.set_xlabel('Health Index Score', fontsize=13, fontweight='bold', color='#34495E')
ax2.set_title('State Rankings (2025)', fontsize=15, fontweight='bold', 
             color='#2C3E50', pad=12)
ax2.set_xlim(0, 90)
ax2.grid(axis='x', alpha=0.2, linestyle='-', linewidth=1)

# ============================================================================
# PLOT 3: MULTI-INDICATOR TRENDS - BOTTOM LEFT
# ============================================================================
ax3 = fig1.add_subplot(gs[1, 0])
ax3.set_facecolor('#FAFBFC')

ax3.plot(years, health_index, 'o-', label='Health Index', 
        linewidth=3, markersize=7, color='#3498DB')
ax3.plot(years, vaccination_coverage, 's-', label='Vaccination %', 
        linewidth=3, markersize=7, color='#2ECC71')
ax3.plot(years, healthcare_access, '^-', label='Healthcare Access', 
        linewidth=3, markersize=7, color='#E67E22')

ax3.set_xlabel('Year', fontsize=13, fontweight='bold', color='#34495E')
ax3.set_ylabel('Score / Percentage', fontsize=13, fontweight='bold', color='#34495E')
ax3.set_title('Multi-Indicator Progress', fontsize=15, fontweight='bold', 
             color='#2C3E50', pad=12)
ax3.legend(loc='upper left', fontsize=10, framealpha=0.9)
ax3.grid(True, alpha=0.2, linestyle='-', linewidth=1)
ax3.set_ylim(40, 100)

# ============================================================================
# PLOT 4: 3D CORRELATION - BOTTOM RIGHT
# ============================================================================
ax4 = fig1.add_subplot(gs[1, 1], projection='3d')
ax4.set_facecolor('#FAFBFC')

colors_3d = cmap_health(np.linspace(0.2, 0.9, len(years)))
ax4.scatter(years, infant_mortality, vaccination_coverage,
           c=colors_3d, s=health_index*5, alpha=0.8,
           edgecolors='white', linewidths=2)

ax4.plot(years, infant_mortality, vaccination_coverage,
        color='gray', alpha=0.3, linewidth=2, linestyle='--')

ax4.set_xlabel('Year', fontsize=10, fontweight='bold', labelpad=8)
ax4.set_ylabel('Infant Mortality', fontsize=10, fontweight='bold', labelpad=8)
ax4.set_zlabel('Vaccination %', fontsize=10, fontweight='bold', labelpad=8)
ax4.set_title('3D Correlation\nMortality × Vaccination', 
             fontsize=13, fontweight='bold', color='#2C3E50', pad=10)
ax4.view_init(elev=25, azim=45)
ax4.grid(True, alpha=0.15)

plt.tight_layout()
plt.show()

print("✅ Dashboard generated successfully!\n")

# ============================================================================
# ANIMATION 1: CLEAN PROGRESSIVE TIMELINE
# ============================================================================
print("="*80)
print("🎬 Generating Animation 1: Progressive Timeline")
print("="*80)

fig_anim1 = plt.figure(figsize=(16, 9), facecolor='white')

# Simple, clean title
fig_anim1.text(0.5, 0.97, 'India Health Index Evolution (2011-2025)', 
              fontsize=22, fontweight='bold', ha='center', va='top', color='#2C3E50')

ax_anim1 = fig_anim1.add_subplot(111)
ax_anim1.set_facecolor('#FAFBFC')

# Animated elements
line_anim1, = ax_anim1.plot([], [], '-', linewidth=5, color='#2E86DE', alpha=0.95)
scatter_anim1 = ax_anim1.scatter([], [], s=300, c=[], cmap=cmap_health,
                                edgecolors='white', linewidths=3, zorder=5, vmin=40, vmax=80)

# Info box - RIGHT SIDE
from matplotlib.patches import FancyBboxPatch
info_box = FancyBboxPatch((0.77, 0.60), 0.20, 0.35, 
                          transform=ax_anim1.transAxes,
                          boxstyle="round,pad=0.015", 
                          edgecolor='#2E86DE', linewidth=3,
                          facecolor='white', zorder=10, alpha=0.95)
ax_anim1.add_patch(info_box)

# Text elements
text_year = ax_anim1.text(0.87, 0.88, '', transform=ax_anim1.transAxes,
                         fontsize=48, fontweight='bold', color='#2E86DE',
                         ha='center', va='top', zorder=11)

text_score = ax_anim1.text(0.87, 0.78, '', transform=ax_anim1.transAxes,
                          fontsize=36, fontweight='bold', color='#10AC84',
                          ha='center', va='top', zorder=11)

text_change = ax_anim1.text(0.87, 0.70, '', transform=ax_anim1.transAxes,
                           fontsize=16, color='#7F8C8D', ha='center', va='top', zorder=11)

text_progress = ax_anim1.text(0.87, 0.63, '', transform=ax_anim1.transAxes,
                             fontsize=13, fontweight='bold', color='#34495E',
                             ha='center', va='top', zorder=11)

# Axes setup
ax_anim1.set_xlim(2010.5, 2025.5)
ax_anim1.set_ylim(40, 82)
ax_anim1.set_xlabel('Year', fontsize=16, fontweight='bold', color='#2C3E50', labelpad=10)
ax_anim1.set_ylabel('Health Index Score', fontsize=16, fontweight='bold', color='#2C3E50', labelpad=10)
ax_anim1.grid(True, alpha=0.15, linestyle='-', linewidth=1.5, color='#BDC3C7')

# Performance zones
zones = [(40, 55, '#FFE5E5', 'Needs Improvement'),
         (55, 65, '#FFF4E5', 'Average'),
         (65, 75, '#E8F8F5', 'Good'),
         (75, 82, '#D5F4E6', 'Excellent')]

for y_min, y_max, color, label in zones:
    ax_anim1.axhspan(y_min, y_max, alpha=0.2, facecolor=color, zorder=0)
    ax_anim1.text(2011, (y_min + y_max)/2, label, fontsize=9, 
                 color='#7F8C8D', va='center', rotation=90)

def init1():
    line_anim1.set_data([], [])
    scatter_anim1.set_offsets(np.empty((0, 2)))
    text_year.set_text('')
    text_score.set_text('')
    text_change.set_text('')
    text_progress.set_text('')
    return (line_anim1, scatter_anim1, text_year, text_score, text_change, text_progress)

def animate1(frame):
    # Clear old fills except scatter
    collections_to_remove = []
    for coll in ax_anim1.collections:
        if coll != scatter_anim1:
            collections_to_remove.append(coll)
    for coll in collections_to_remove:
        coll.remove()
    
    x_data = years[:frame+1]
    y_data = health_index[:frame+1]
    
    line_anim1.set_data(x_data, y_data)
    
    if len(x_data) > 0:
        points = np.column_stack([x_data, y_data])
        scatter_anim1.set_offsets(points)
        scatter_anim1.set_array(y_data)
        ax_anim1.fill_between(x_data, y_data, alpha=0.2, color='#2E86DE', zorder=1)
    
    if frame < len(years):
        text_year.set_text(f'{years[frame]}')
        text_score.set_text(f'{health_index[frame]:.1f}')
        
        if frame > 0:
            change = health_index[frame] - health_index[frame-1]
            arrow = '▲' if change > 0 else '▼'
            color = '#27AE60' if change > 0 else '#E74C3C'
            text_change.set_text(f'{arrow} {abs(change):.1f} pts')
            text_change.set_color(color)
        else:
            text_change.set_text('Baseline')
            text_change.set_color('#7F8C8D')
        
        progress = (frame + 1) / len(years) * 100
        text_progress.set_text(f'Progress: {progress:.0f}%')
    
    return (line_anim1, scatter_anim1, text_year, text_score, text_change, text_progress)

anim1 = FuncAnimation(fig_anim1, animate1, init_func=init1,
                     frames=len(years), interval=1000, blit=True, repeat=True)

plt.tight_layout(rect=[0, 0, 1, 0.95])

# Force draw first frame
animate1(0)
fig_anim1.canvas.draw()

plt.show()

print("✅ Animation 1 completed!")
print("   Animation speed: 1 second per year")
print("   Total duration: 15 seconds (loops continuously)\n")

# ============================================================================
# ANIMATION 2: RACING BARS
# ============================================================================
print("="*80)
print("🎬 Generating Animation 2: Racing Indicators")
print("="*80)

fig_anim2 = plt.figure(figsize=(14, 8), facecolor='white')

fig_anim2.text(0.5, 0.96, 'Health Indicators Progress Race', 
              fontsize=20, fontweight='bold', ha='center', va='top', color='#2C3E50')

ax_anim2 = fig_anim2.add_subplot(111)
ax_anim2.set_facecolor('#FAFBFC')

indicators = ['Health Index', 'Vaccination', 'Healthcare', 'Life Expectancy']
colors_race = ['#2E86DE', '#10AC84', '#FFA502', '#5F27CD']
y_pos = np.arange(len(indicators))

# Create bars with initial values (will animate from current state)
initial_values = [health_index[0], vaccination_coverage[0], healthcare_access[0], (life_expectancy[0] - 60) * 2]
bars = ax_anim2.barh(y_pos, initial_values, height=0.6, color=colors_race, 
                     edgecolor='white', linewidth=3, alpha=0.9)

value_labels = []
for i, (color, val) in enumerate(zip(colors_race, initial_values)):
    lbl = ax_anim2.text(val + 2.5, i, f'{val:.1f}', ha='left', va='center', fontsize=16, 
                       fontweight='bold', color='white',
                       bbox=dict(boxstyle='round,pad=0.3', facecolor=color, 
                                edgecolor='white', linewidth=2))
    value_labels.append(lbl)

year_text = ax_anim2.text(0.5, 0.90, f'{years[0]}', transform=ax_anim2.transAxes,
                         fontsize=44, fontweight='bold', color='#2C3E50', ha='center')

progress_text = ax_anim2.text(0.5, 0.03, '█░░░░░░░░░░░░░░░░░░░  7% Complete', transform=ax_anim2.transAxes,
                             fontsize=12, fontweight='bold', color='#7F8C8D', ha='center')

ax_anim2.set_xlim(0, 105)
ax_anim2.set_ylim(-0.7, 3.7)
ax_anim2.set_yticks(y_pos)
ax_anim2.set_yticklabels(indicators, fontsize=14, fontweight='bold')
ax_anim2.set_xlabel('Score / Percentage', fontsize=15, fontweight='bold', color='#2C3E50')
ax_anim2.grid(axis='x', alpha=0.15, linestyle='-', linewidth=1.5)

for val in [50, 75, 100]:
    ax_anim2.axvline(x=val, color='gray', linestyle='--', alpha=0.3, linewidth=2)

def init2():
    for bar in bars:
        bar.set_width(0)
    for lbl in value_labels:
        lbl.set_text('')
        lbl.set_position((0, 0))
    year_text.set_text('')
    progress_text.set_text('')
    return tuple(list(bars) + value_labels + [year_text, progress_text])

def animate2(frame):
    values = [
        health_index[frame],
        vaccination_coverage[frame],
        healthcare_access[frame],
        (life_expectancy[frame] - 60) * 2
    ]
    
    # Update bar widths
    for i, (bar, val) in enumerate(zip(bars, values)):
        bar.set_width(val)
    
    # Update value labels
    for i, (lbl, bar, val) in enumerate(zip(value_labels, bars, values)):
        x_pos = val + 2.5
        y_pos = bar.get_y() + bar.get_height() / 2
        lbl.set_position((x_pos, y_pos))
        lbl.set_text(f'{val:.1f}')
    
    # Update year display
    year_text.set_text(f'{years[frame]}')
    
    # Update progress bar
    prog = (frame + 1) / len(years) * 100
    num_filled = int(prog / 5)
    bar_prog = '█' * num_filled + '░' * (20 - num_filled)
    progress_text.set_text(f'{bar_prog}  {prog:.0f}% Complete')
    
    return tuple(list(bars) + value_labels + [year_text, progress_text])

anim2 = FuncAnimation(fig_anim2, animate2, init_func=init2,
                     frames=len(years), interval=1000, blit=True, repeat=True)

plt.tight_layout(rect=[0, 0, 1, 0.94])

# Force draw the first frame
animate2(0)
fig_anim2.canvas.draw()

plt.show()

print("✅ Animation 2 completed!")
print("   Note: If bars aren't moving, try closing and reopening the window")
print("   Animation runs at 1 second per year (15 seconds total)\n")

# ============================================================================
# SUMMARY
# ============================================================================
print("="*80)
print("📊 VISUALIZATION SUMMARY")
print("="*80)
print(f"\n✅ Dashboard: 4 comprehensive plots")
print(f"✅ Animation 1: Progressive timeline with info panel")
print(f"✅ Animation 2: Racing bar indicators")
print(f"\n📈 Health Index: {health_index[0]:.1f} → {health_index[-1]:.1f} (+{((health_index[-1]-health_index[0])/health_index[0]*100):.1f}%)")
print(f"💉 Vaccination: {vaccination_coverage[0]:.0f}% → {vaccination_coverage[-1]:.0f}%")
print(f"👶 Infant Mortality: {infant_mortality[0]:.1f} → {infant_mortality[-1]:.1f} per 1000")
print(f"🏆 Top State: {states[-1]} ({state_scores[-1]:.1f})")
print("="*80 + "\n")