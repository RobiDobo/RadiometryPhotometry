import matplotlib.pyplot as plt
import numpy as np

# Analiza fotometrică completă pentru toate unghiurile și distanțele curbe teoretice vs puncte masurate, scara logaritmica

distante_cm = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
distante_m = distante_cm / 100.0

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

intensitati_0 = np.array(date_masurate[0]) * (distante_m**2)
I_avg = np.mean(intensitati_0)
I_median = np.median(intensitati_0)
I_std = np.std(intensitati_0)

def calculate_E_theo(d, I, unghi_deg):
    return (I / d**2) * np.cos(np.radians(unghi_deg))

plt.figure(figsize=(12, 8))

highlight_colors = {0: 'red', 30: 'blue', 50: 'green', 80: 'purple'}
d_fine = np.linspace(0.1, 1.00, 200) 
    
for unghi in sorted(date_masurate.keys()):
    if unghi in highlight_colors:
        color = highlight_colors[unghi]
        alpha = 1.0
        lw = 2.5
        z = 5
        lbl = f"{unghi}° (Măsurat + Teorie)"
    else:
        color = 'lightgray' 
        alpha = 0.3
        lw = 1
        z = 2
        lbl = ""

    y_vals = np.array(date_masurate[unghi])
    mask = y_vals > 0
    plt.scatter(distante_cm[mask], y_vals[mask], color=color, s=40, alpha=alpha, zorder=z)
    
    y_theo = calculate_E_theo(d_fine, I_avg, unghi)
    y_theo_plot = np.where(y_theo > 0.01, y_theo, np.nan) 
    plt.plot(d_fine * 100, y_theo_plot, color=color, linestyle='--', alpha=alpha, linewidth=lw, label=lbl)

plt.yscale('log')
plt.ylim(0.5, 2500) 
plt.xlim(5, 105)
plt.xticks(distante_cm)

plt.title(f"Analiză Fotometrică (Scară Logaritmică)\n" +
          fr"$I_{{avg}} \approx {I_avg:.2f}$ cd | $I_{{median}} \approx {I_median:.2f}$ cd", fontsize=14)

plt.xlabel("Distanța (cm)", fontsize=12)
plt.ylabel("Iluminare (Lux) - Log Scale", fontsize=12)
plt.grid(True, which="both", linestyle=':', alpha=0.5)
plt.legend(title="Unghiuri Evidențiate", loc='upper right')

plt.tight_layout()
plt.show()

print(f"Statistici Intensitate (0°):\nMedia: {I_avg:.2f} cd\nMediana: {I_median:.2f} cd\nDeviația Std: {I_std:.2f} cd")