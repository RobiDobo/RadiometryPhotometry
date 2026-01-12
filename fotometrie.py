import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data_argintie = {
    "0°": [1029, 177, 76],
    "45°": [377, 111, 37],
    "90°": [2.6, 1.1, 0.7]
}

data_rosie = {
    "0°": [52, 4.7, 1.8],
    "45°": [6.2, 1.8, 0.7],
    "90°": [0.6, 0, 0]
}

data_telefon = {
    "0°": [385, 87, 32],
    "45°": [111, 31, 15],
    "90°": [2.1, 1.1, 0.7]
}

distante = [30, 60, 100]

def plot_heatmap(data_dict, title, ax):
    df = pd.DataFrame(data_dict, index=distante)
    sns.heatmap(df, annot=True, fmt='g', cmap='YlOrRd', ax=ax, cbar_kws={'label': 'Intensitate (Lux)'})
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_ylabel('Distanța (cm)')
    ax.set_xlabel('Unghiul (°)')
    ax.invert_yaxis()

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

plot_heatmap(data_argintie, "Lanternă LED", axes[0])
plot_heatmap(data_rosie, "Lanternă Halogen", axes[1])
plot_heatmap(data_telefon, "Lanternă Telefon S-24", axes[2])

plt.tight_layout()
plt.show()