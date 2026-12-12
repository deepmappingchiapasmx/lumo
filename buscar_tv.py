#!/usr/bin/env python3
"""
Busca tu Smart TV Samsung en la red local (doble clic en Buscar_TV.bat).
Muestra IP, modelo, versión de Tizen, si admite mandos y si el Modo desarrollador está activo.
"""
import json, socket, urllib.request
from concurrent.futures import ThreadPoolExecutor

def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1)); return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()

def puerto_abierto(ip, port=8001):
    try:
        with socket.create_connection((ip, port), timeout=0.4):
            return True
    except Exception:
        return False

def info(ip):
    try:
        with urllib.request.urlopen("http://%s:8001/api/v2/" % ip, timeout=2) as r:
            return json.loads(r.read().decode("utf-8", "ignore"))
    except Exception:
        return None

def main():
    mi_ip = ip_local()
    base = ".".join(mi_ip.split(".")[:3])
    print("Tu PC: %s  ·  Buscando TVs Samsung en %s.1-254 ...\n" % (mi_ip, base))
    ips = ["%s.%d" % (base, i) for i in range(1, 255)]
    with ThreadPoolExecutor(64) as ex:
        candidatos = [ip for ip, ok in zip(ips, ex.map(puerto_abierto, ips)) if ok]
    encontradas = []
    for ip in candidatos:
        d = info(ip)
        if not d:
            continue
        dev = d.get("device", {})
        encontradas.append(ip)
        dm = str(dev.get("developerMode", "?"))
        print("=" * 60)
        print(" TV:               %s" % (dev.get("name") or d.get("name", "Samsung TV")))
        print(" IP:               %s" % ip)
        print(" Modelo:           %s" % dev.get("modelName", "?"))
        print(" Sistema:          %s" % dev.get("OS", "Tizen"))
        print(" Admite mandos:    %s" % {"true": "Sí", "false": "No"}.get(str(dev.get("GamePadSupport", "")).lower(), "No indicado"))
        print(" Modo desarrollador: %s" % ("ACTIVO (IP del PC: %s)" % dev.get("developerIP") if dm == "1" else "apagado"))
        if dm == "1" and dev.get("developerIP") != mi_ip:
            print("   ¡Ojo! La TV apunta a la IP %s, pero este PC es %s. Cámbiala en el menú 12345." % (dev.get("developerIP"), mi_ip))
        if dm != "1":
            print("   Para instalar la app: Apps > (botón ajustes) > pulsa 1 2 3 4 5 > Developer mode ON > IP del PC: %s" % mi_ip)
    print("=" * 60)
    if not encontradas:
        print("No encontré ninguna TV Samsung. Comprueba que esté encendida y en la misma red que este PC.")
    else:
        with open("tv_detectada.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(encontradas))
        print("\nIP guardada en tv_detectada.txt")

if __name__ == "__main__":
    main()
