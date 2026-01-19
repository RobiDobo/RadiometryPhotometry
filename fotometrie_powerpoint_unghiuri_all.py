import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Analiza fotometrică completă pentru toate unghiurile și distanțele curbe teoretice vs puncte masurate, scara liniara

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

print(f"Intensitate Medie I_avg: {I_avg:.2f} cd")
print(f"Intensitate Mediană I_median: {I_median:.2f} cd")
print(f"Deviația Standard I_std: {I_std:.2f} cd")

def calculate_E_theo(d, I, unghi_deg):
    return (I / d**2) * np.cos(np.radians(unghi_deg))

def genereaza_analiza_completa(date, dist_m, I_ref):
    dist_cm = dist_m * 100
    unghiuri_valide = [u for u in date.keys() if u != 90]
    
    erori_detaliate = {}
    for unghi in unghiuri_valide:
        meas = np.array(date[unghi])
        theo = (I_ref / dist_m**2) * np.cos(np.radians(unghi))
        erori_detaliate[f"{unghi}°"] = np.round(np.abs(meas - theo), 2)
    
    df_delta_e = pd.DataFrame(erori_detaliate, index=dist_cm.astype(int))
    df_delta_e.index.name = "Dist (cm)"

    stats_distante = []
    for i, d_cm in enumerate(dist_cm):
        erori_punctuale_abs = [erori_detaliate[f"{u}°"][i] for u in unghiuri_valide]
          
        erori_punctuale_rel = []
        for unghi in unghiuri_valide:
            iluminanta_teoretic = (I_ref / dist_m[i]**2) * np.cos(np.radians(unghi))
            if iluminanta_teoretic > 0:
                erori_punctuale_rel.append(abs(date[unghi][i] - iluminanta_teoretic) / iluminanta_teoretic) 
            if unghi == 10:
                print(f"Distanța {d_cm:.1f} cm | E_teo(10°) = {iluminanta_teoretic:.2f} lux")
        stats_distante.append({
            "Distanța (cm)": int(d_cm),
            "MAE (Lux)": np.mean(erori_punctuale_abs),
            "Suma Er Abs (Lux)": np.sum(erori_punctuale_abs), 
            "Eroare Relativă (%)": np.mean(erori_punctuale_rel) * 100
        })

    stats_unghiuri = []
    for unghi in unghiuri_valide:
        abs_err = erori_detaliate[f"{unghi}°"]
        meas = np.array(date[unghi])
        theo = (I_ref / dist_m**2) * np.cos(np.radians(unghi))
        
        stats_unghiuri.append({
            "Unghi": f"{unghi}°",
            "MAE (Lux)": np.mean(abs_err),
            "Total Delta E": np.sum(abs_err),
            "RelErr (%)": np.mean(np.abs((meas - theo) / (theo))) * 100
        })

    print("\n" + "="*70)
    print("TABEL DETALIAT: ERORI ABSOLUTE ΔE (Lux) PER PUNCT")
    print("="*70)
    print(df_delta_e)
    
    print("\n" + "="*70)
    print("STATISTICI PE DISTANȚE (Media unghiurilor)")
    print("="*70)
    print(pd.DataFrame(stats_distante).to_string(index=False))
    
    print("\n" + "="*70)
    print("STATISTICI PE UNGHIURI (Media distanțelor)")
    print("="*70)
    print(pd.DataFrame(stats_unghiuri).to_string(index=False))
    
genereaza_analiza_completa(date_masurate, distante_m, I_avg)

plt.figure(figsize=(12, 8))
d_fine = np.linspace(0.1, 1.05, 100)
highlight_angles = {0: 'red', 30: 'blue', 50: 'green', 90: 'purple'}

for unghi in sorted(date_masurate.keys()):
    if unghi in highlight_angles:
        culoare, alpha_val, lw, z = highlight_angles[unghi], 1.0, 2.5, 5
        label_txt = f"{unghi}° (Măsurat + Teorie)"
    else:
        culoare, alpha_val, lw, z = 'lightgray', 0.2, 1, 2
        label_txt = ""

    plt.scatter(distante_cm, date_masurate[unghi], color=culoare, s=40, alpha=alpha_val, zorder=z)
    y_theo = calculate_E_theo(d_fine, I_avg, unghi)
    plt.plot(d_fine * 100, y_theo, color=culoare, linestyle='--', alpha=alpha_val, linewidth=lw, label=label_txt)

plt.yscale('linear')
plt.ylim(0, 1750)
plt.xlim(5, 105)
plt.title(fr"Verificarea Legii combinate a Radiometriei ($I \approx {I_avg:.2f}$ cd)", fontsize=14)
plt.xlabel("Distanța (cm)", fontsize=12)
plt.ylabel("Iluminare (Lux)", fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()