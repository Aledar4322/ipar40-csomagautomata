import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(11, 5.5), dpi=300)
ax.set_xlim(0, 11)
ax.set_ylim(0, 5.5)
ax.axis('off')

def draw_box(x, y, w, h, title, body, color="#E8F1F8", edge="#2B5C8F"):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                                 facecolor=color, edgecolor=edge, linewidth=1.8)
    ax.add_patch(box)
    ax.text(x + w/2, y + h - 0.35, title, ha='center', va='top',
            fontsize=9.5, fontweight='bold', color='#102A43')
    ax.text(x + w/2, y + h - 0.72, body, ha='center', va='top',
            fontsize=8.2, color='#243B53', linespacing=1.35)

# Cím
ax.text(5.5, 5.2, "A csomagautomata-felügyeleti rendszer architektúrája és 0-ad rendű adatfolyama (DFD)",
        ha='center', va='center', fontsize=11, fontweight='bold', color='#102A43')

# 1. Fizikai folyamat és szenzorok
draw_box(0.3, 2.7, 2.7, 1.9,
         "1. Fizikai réteg & Szenzorok\n(szimulator.py)",
         "• 10 rekeszes terminál (R01–R10)\n• Foglaltság-érzékelő (bool)\n• Ajtó mikrokapcsoló (bool)\n• Prellezési zaj (5 ms) + hibainjektálás",
         color="#FFF4E5", edge="#C05621")

# 2. Kommunikációs adatút
draw_box(3.8, 2.7, 2.8, 1.9,
         "2. Publish / Subscribe Adatút\n(MQTT Bróker, QoS 1)",
         "• Topic: sze/ipar4/csomagautomata/\n  A01/telemetria\n• Formátum: JSON payload\n• Átlagos késleltetés: 38 ms",
         color="#E6FFFA", edge="#2C7A7B")

# 3. Logikai feldolgozás
draw_box(7.4, 2.7, 3.2, 1.9,
         "3. Logikai réteg & Verifikáció\n(feliratkozo.py)",
         "• 50 ms szoftveres zajszűrés (debounce)\n• 10 s nyitva maradási küszöb\n• Naplózás (meresi_naplo.csv)\n• Riasztás generálás (< 105 ms)",
         color="#EBF8FF", edge="#2B6CB0")

# 4. Emberi komponens / Beavatkozás
draw_box(3.8, 0.4, 2.8, 1.5,
         "4. Emberi / Beavatkozási pont\n(Diszpécser & Aktuátor)",
         "• Riasztás megjelenítése\n• Távoli rekeszzár-vezérlés / szerviz\n• Nyitva maradási idő csökkentése",
         color="#FAF5FF", edge="#6B46C1")

# Nyilak és adatcímkék
arrow_kw = dict(arrowstyle="-|>,head_length=0.6,head_width=0.35", lw=1.8, color="#334E68")

ax.annotate("", xy=(3.68, 3.65), xytext=(3.12, 3.65), arrowprops=arrow_kw)
ax.text(3.4, 3.85, "JSON\n(10 Hz)", ha='center', va='bottom', fontsize=7.8, fontweight='bold')

ax.annotate("", xy=(7.28, 3.65), xytext=(6.72, 3.65), arrowprops=arrow_kw)
ax.text(7.0, 3.85, "MQTT\nQoS 1", ha='center', va='bottom', fontsize=7.8, fontweight='bold')

# Visszacsatolás / riasztás a diszpécser felé
ax.annotate("", xy=(6.72, 1.15), xytext=(9.0, 2.58),
            arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.35", lw=1.8,
                            color="#6B46C1", connectionstyle="angle,angleA=-90,angleB=0,rad=8"))
ax.text(8.15, 1.45, "Riasztási esemény\n(FAULT_DOOR_STUCK)", ha='center', va='center',
        fontsize=7.8, fontweight='bold', color="#553C9A")

# Beavatkozás a fizikai réteg felé
ax.annotate("", xy=(1.65, 2.58), xytext=(3.68, 1.15),
            arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.35", lw=1.8,
                            color="#C05621", linestyle="--",
                            connectionstyle="angle,angleA=180,angleB=90,rad=8"))
ax.text(2.35, 1.45, "Beavatkozási parancs\n(zárás / karbantartás)", ha='center', va='center',
        fontsize=7.8, fontweight='bold', color="#9C4221")

plt.tight_layout()
plt.savefig("architektura.png", dpi=300)
print("Kész: architektura.png legenerálva!")