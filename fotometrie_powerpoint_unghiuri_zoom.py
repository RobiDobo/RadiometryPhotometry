import matplotlib.pyplot as plt
import numpy as np
# Analiza fotometrică completă pentru toate unghiurile și distanțele curbe teoretice vs puncte masurate, scara liniara, zoom pe distanțele mari (40-100 cm)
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

I_avg = np.mean(np.array(date_masurate[0]) * (distante_m**2))

def calculate_E_theo(d, I, unghi_deg):
    return (I / d**2) * np.cos(np.radians(unghi_deg))

plt.figure(figsize=(12, 7))
d_fine = np.linspace(0.4, 1.05, 100) 

highlight_angles = {0: 'red', 30: 'blue', 50: 'green', 90: 'purple'}

for unghi in sorted(date_masurate.keys()):
    if unghi in highlight_angles:
        culoare = highlight_angles[unghi]
        alpha_val = 1.0
        linewidth = 2.5
        label_txt = f"{unghi}°"
    else:
        culoare = 'lightgray'
        alpha_val = 0.2
        linewidth = 1
        label_txt = ""

    mask = distante_cm >= 40
    plt.scatter(distante_cm[mask], np.array(date_masurate[unghi])[mask], 
                color=culoare, s=60, alpha=alpha_val, zorder=5)
    
    y_theo = calculate_E_theo(d_fine, I_avg, unghi)
    plt.plot(d_fine * 100, y_theo, color=culoare, linestyle='--', 
             alpha=alpha_val, linewidth=linewidth, label=label_txt)

plt.xlim(38, 105) 
plt.ylim(0, 180)  

plt.title("Zoom Distanțe 40 - 100 cm, la intensități mici", fontsize=14)
plt.xlabel("Distanța (cm)", fontsize=12)
plt.ylabel("Iluminare (Lux)", fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(title="Unghiuri", loc='upper right')

plt.tight_layout()
plt.show()