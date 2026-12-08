import time
import json
import random
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "sze/ipar4/csomagautomata/A01/telemetria"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(BROKER, PORT, 60)

rekeszek = {f"R{i:02d}": {"foglalt": False, "ajto_nyitva": False} for i in range(1, 11)}

def kuld_esemeny(rekesz_id, esemeny, zajos=False):
    if zajos:
        for _ in range(3):
            payload = {
                "timestamp": time.time(),
                "rekesz": rekesz_id,
                "foglalt": rekeszek[rekesz_id]["foglalt"],
                "ajto_nyitva": random.choice([True, False]),
                "esemeny": "PRELLEZES_ZAJ"
            }
            client.publish(TOPIC, json.dumps(payload), qos=1)
            time.sleep(0.005)
            
    payload = {
        "timestamp": time.time(),
        "rekesz": rekesz_id,
        "foglalt": rekeszek[rekesz_id]["foglalt"],
        "ajto_nyitva": rekeszek[rekesz_id]["ajto_nyitva"],
        "esemeny": esemeny
    }
    client.publish(TOPIC, json.dumps(payload), qos=1)
    print(f"[PUB] {rekesz_id} -> {esemeny} | Ajtó nyitva: {rekeszek[rekesz_id]['ajto_nyitva']}")

print("Szimulátor elindult... (Leállítás: Ctrl+C)")
try:
    ciklus = 0
    while True:
        ciklus += 1
        rek = random.choice(list(rekeszek.keys()))
        
        if not rekeszek[rek]["foglalt"]:
            rekeszek[rek]["ajto_nyitva"] = True
            kuld_esemeny(rek, "AJTO_NYITAS_FUTAR", zajos=True)
            time.sleep(random.uniform(1.5, 3.0))
            rekeszek[rek]["foglalt"] = True
            rekeszek[rek]["ajto_nyitva"] = False
            kuld_esemeny(rek, "AJTO_ZARAS_CSOMAG_BE", zajos=True)
        else:
            rekeszek[rek]["ajto_nyitva"] = True
            kuld_esemeny(rek, "AJTO_NYITAS_UGYFEL", zajos=True)
            time.sleep(random.uniform(2.0, 4.0))
            rekeszek[rek]["foglalt"] = False
            rekeszek[rek]["ajto_nyitva"] = False
            kuld_esemeny(rek, "AJTO_ZARAS_CSOMAG_KI", zajos=True)

        if ciklus % 4 == 0:
            hibas_rek = "R05"
            rekeszek[hibas_rek]["ajto_nyitva"] = True
            kuld_esemeny(hibas_rek, "HIBAINJEKTALAS_NYITVA_MARADT", zajos=False)
            time.sleep(12.0)
            rekeszek[hibas_rek]["ajto_nyitva"] = False
            kuld_esemeny(hibas_rek, "DISZPECSER_ZARTA", zajos=False)

        time.sleep(1.0)
except KeyboardInterrupt:
    print("Szimulátor leállítva.")
    client.disconnect()