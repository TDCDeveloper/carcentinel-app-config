import json
import sys


def fail(message):
    print(f"app_config.json inválido: {message}")
    sys.exit(1)


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


with open("app_config.json", encoding="utf-8") as f:
    try:
        doc = json.load(f)
    except json.JSONDecodeError as e:
        fail(f"JSON mal formado ({e})")

if not isinstance(doc, dict):
    fail("la raíz debe ser un objeto")
if doc.get("schema") != 1 or not is_int(doc.get("schema")):
    fail("schema debe ser 1")

for platform in ("android", "ios"):
    builds = doc.get(platform)
    if not isinstance(builds, dict):
        fail(f"falta {platform}")
    low, high = builds.get("min_build"), builds.get("latest_build")
    if not is_int(low) or not is_int(high):
        fail(f"{platform}: min_build y latest_build deben ser enteros")
    if low < 0:
        fail(f"{platform}: min_build no puede ser negativo")
    if high < low:
        fail(f"{platform}: latest_build debe ser >= min_build")

fleet = doc.get("fleetcentinel")
if not isinstance(fleet, dict):
    fail("falta fleetcentinel")
for key in ("show_dialog", "show_in_login"):
    if not isinstance(fleet.get(key), bool):
        fail(f"fleetcentinel.{key} debe ser true o false")
blocking = fleet.get("dialog_blocking")
if blocking is not None and not isinstance(blocking, bool):
    fail("fleetcentinel.dialog_blocking debe ser true o false")

print("app_config.json válido")
