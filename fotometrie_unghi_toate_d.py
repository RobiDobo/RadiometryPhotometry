import matplotlib.pyplot as plt
import numpy as np

distante_exp = np.array([0.3, 0.6, 1.0])

y_tel_0  = np.array([385, 87, 32])
y_tel_45 = np.array([111, 31, 15])
y_tel_90 = np.array([2.1, 1.1, 0.7])

I_values = y_tel_0 * (distante_exp ** 2)
I_mediu = np.mean(I_values)
print(f"Intensitatea medie calculata a telefonului: {I_mediu:.2f} Candela")

d_plot = np.linspace(0.25, 1.05, 100)

E_theo_0 = (I_mediu / d_plot**2) * np.cos(np.radians(0))
E_theo_45 = (I_mediu / d_plot**2) * np.cos(np.radians(45))
E_theo_90 = (I_mediu / d_plot**2) * np.cos(np.radians(90))

plt.figure(figsize=(10, 6))

plt.plot(d_plot*100, E_theo_0, 'r--', label='Model Teoretic 0°', linewidth=2)
plt.plot(d_plot*100, E_theo_45, 'g--', label='Model Teoretic 45°', linewidth=2)
plt.plot(d_plot*100, E_theo_90, 'b--', label='Model Teoretic 90°', linewidth=2)

plt.scatter(distante_exp*100, y_tel_0, color='red', s=100, label='Măsurat 0°', zorder=5)
plt.scatter(distante_exp*100, y_tel_45, color='green', s=100, marker='^', label='Măsurat 45°', zorder=5)
plt.scatter(distante_exp*100, y_tel_90, color='blue', s=100, marker='s', label='Măsurat 90°', zorder=5)

plt.title(f"Verificare Completă: Legea Distanței + Unghiului\n(Sursa: Telefon S-24, I ≈ {I_mediu:.1f} cd)", fontsize=14)
plt.xlabel("Distanța (cm)", fontsize=12)
plt.ylabel("Iluminare (Lux)", fontsize=12)
plt.grid(True, which="both", linestyle='--', alpha=0.7)
plt.legend()

plt.tight_layout()
plt.show()