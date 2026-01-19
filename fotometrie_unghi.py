import matplotlib.pyplot as plt
import numpy as np
#teoretic vs masurat
angles = np.array([0, 45, 90])
angles_rad = np.radians(angles)

y_argintie = np.array([1029, 377, 2.6])
y_rosie = np.array([52, 6.2, 0.6])
y_telefon = np.array([385, 111, 2.1])

theory_argintie = y_argintie[0] * np.cos(angles_rad)
theory_rosie = y_rosie[0] * np.cos(angles_rad)
theory_telefon = y_telefon[0] * np.cos(angles_rad)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

def plot_comparison(ax, measured, theory, title, color):
    ax.plot(angles, theory, 'k--', label='Teoretic', linewidth=2, alpha=0.6)
    ax.plot(angles, measured, marker='o', markersize=10, linewidth=3, color=color, label='Experimental')
    ax.fill_between(angles, measured, alpha=0.2, color=color)
    
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel('Unghi (°)')
    ax.set_ylabel('Intensitate (Lux)')
    ax.set_xticks([0, 45, 90])
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend()

plot_comparison(axes[0], y_argintie, theory_argintie, "Lanterna LED (30cm)", 'blue')
plot_comparison(axes[1], y_rosie, theory_rosie, "Lanterna Halogen (30cm)", 'red')
plot_comparison(axes[2], y_telefon, theory_telefon, "Telefon S-24 (30cm)", 'orange')

plt.tight_layout()
plt.show()