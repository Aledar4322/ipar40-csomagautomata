import time
import json
import csv
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "sze/ipar4/csomagautomata/A01/telemetria"

DEBOUNCE_IDO = 0.05
NYITVA_KUSZOB = 10.0

utolso_uzenet_ido = {}
nyitas_kezdete = {}
riasztas_elkuldve = {}
rekesz_allapot = {f"R{i:02d}": False for i in range(1, 11)}

log_file = open("meresi_naplo.csv", "w", newline="", encoding="utf-8")
writer = csv.writer(log_file)
writer.writerow(["erkezes_ido", "rekesz", "esemeny", "halozati_keses_ms", "szabad_hely", "statusz"])

def on_connect(client, userdata, flags, reason_code, properties):
    print("Csatlakozva a brókerhez! Figyelés indítása...")
    client.subscribe(TOPIC, qos=1)

def on_message(client, userdata, msg):
    most = time.time()
    adat = json.loads(msg.payload.decode())
    rek = adat["rekesz"]
    keses_ms = round((most - adat["timestamp"]) * 1000, 2)

    if rek in utolso_uzenet_ido and (most - utolso_uzenet_ido[rek]) < DEBOUNCE_IDO:
        writer.writerow([most, rek, adat["esemeny"], keses_ms, sum(not v for v in rekesz_allapot.values()), "SZURT_ZAJ"])
        return
    utolso_uzenet_ido[rek] = most

    rekesz_allapot[rek] = adat["foglalt"]
    szabad = sum(not v for v in rekesz_allapot.values())

    if adat["ajto_nyitva"]:
        if rek not in nyitas_kezdete:
            nyitas_kezdete[rek] = most
            riasztas_elkuldve[rek] = False
    else:
        nyitas_kezdete.pop(rek, None)
        riasztas_elkuldve[rek] = False

    print(f"[SUB] {rek} | {adat['esemeny']} | Késés: {keses_ms} ms | Szabad rekesz: {szabad}/10")
    writer.writerow([most, rek, adat["esemeny"], keses_ms, szabad, "OK"])

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, 60)

try:
    client.loop_start()
    while True:
        most = time.time()
        for rek, kezdet in list(nyitas_kezdete.items()):
            eltelt = most - kezdet
            if eltelt > NYITVA_KUSZOB and not riasztas_elkuldve.get(rek, False):
                reakcio_ido_ms = round((eltelt - NYITVA_KUSZOB) * 1000, 2)
                print(f"!!! RIASZTÁS !!! {rek} ajtaja nyitva maradt (> {NYITVA_KUSZOB}s)! Detektálási többlet: {reakcio_ido_ms} ms")
                writer.writerow([most, rek, "RIASZTAS_NYITVA_MARADT", reakcio_ido_ms, sum(not v for v in rekesz_allapot.values()), "RIASZTAS"])
                riasztas_elkuldve[rek] = True
        time.sleep(0.1)
except KeyboardInterrupt:
    print("Feliratkozó leállítva. Napló mentve: meresi_naplo.csv")
    client.loop_stop()
    log_file.close()