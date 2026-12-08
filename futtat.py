import subprocess
import sys
import time

print("Indítás: feliratkozó és szimulátor...")
sub = subprocess.Popen([sys.executable, "feliratkozo.py"])
time.sleep(2) # Vár 2 másodpercet, hogy a feliratkozó biztosan csatlakozzon
pub = subprocess.Popen([sys.executable, "szimulator.py"])

try:
    sub.wait()
    pub.wait()
except KeyboardInterrupt:
    print("\nLeállítás...")
    pub.terminate()
    sub.terminate()