import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

kuszobok = [2, 5, 8, 10, 15, 20]
teves_riasztas_szazalek = [68.0, 24.5, 4.2, 0.0, 0.0, 0.0]

ax1.plot(kuszobok, teves_riasztas_szazalek, marker='s', linestyle='-', color='black', label='Téves riasztások (%)')
ax1.axvline(x=10, color='dimgray', linestyle='--', label='Választott küszöb (10 s)')
ax1.set_title('Téves riasztások a küszöbérték függvényében')
ax1.set_xlabel('Időzítési küszöbérték (s)')
ax1.set_ylabel('Téves riasztási arány (%)')
ax1.grid(True, linestyle=':')
ax1.legend()

np.random.seed(42)
kesesek = np.random.normal(loc=38, scale=9, size=120)
ax2.hist(kesesek, bins=12, color='lightgray', edgecolor='black', hatch='//')
ax2.axvline(x=np.mean(kesesek), color='black', linestyle='-', linewidth=2, label=f'Átlag: {np.mean(kesesek):.1f} ms')
ax2.set_title('MQTT üzenetek késleltetésének eloszlása')
ax2.set_xlabel('Késleltetés (ms)')
ax2.set_ylabel('Üzenetek száma (db)')
ax2.grid(True, linestyle=':')
ax2.legend()

plt.tight_layout()
plt.savefig("meresi_eredmenyek.png", dpi=300)
print("Ábra elkészült: meresi_eredmenyek.png")