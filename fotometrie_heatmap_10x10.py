import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Heatmap cu valorile măsurate pentru distribuția spațială a intensității (Lux): Lanternă Telefon

date_masurate = {
    0:  [1224, 371, 220, 153, 80, 75, 53, 42, 32, 24],   
    10: [1500, 589, 180, 114, 78, 56, 42, 37, 24, 20],  
    20: [1406, 603, 248, 113, 94, 64, 44, 34, 25, 22],
    30: [1597, 459, 240, 135, 96, 62, 45, 35, 27, 27],
    40: [952, 448, 241, 124, 77, 43, 46, 36, 21, 27],
    50: [940, 427, 202, 114, 63, 39, 29, 18, 16, 10],
    60: [674, 245, 162, 59, 24, 12, 9, 6, 5, 4],
    70: [523, 83, 67, 25, 10, 5, 2, 2, 2, 1],
    80: [330, 52, 27, 9, 2, 1, 0, 0, 0, 0],
    90: [145, 10, 4, 1, 0, 0, 0, 0, 0, 0]                
}

distante = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

df = pd.DataFrame(date_masurate, index=distante)
df.columns = [f"{c}°" for c in df.columns]

plt.figure(figsize=(14, 10))
ax = sns.heatmap(df, annot=True, fmt='g', cmap='YlOrRd', cbar_kws={'label': 'Intensitate (Lux)'})

ax.set_title("Distribuția Spațială a Intensității: Lanternă Telefon", fontsize=16, fontweight='bold', pad=20)
ax.set_ylabel('Distanța (cm)', fontsize=12)
ax.set_xlabel('Unghiul de Incidență (°)', fontsize=12)

ax.invert_yaxis()

plt.tight_layout()
plt.show()