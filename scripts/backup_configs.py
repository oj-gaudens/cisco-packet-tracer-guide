#!/usr/bin/env python3
"""Sauvegarde la running-config de chaque équipement dans backups/<date>/."""
import os, sys, datetime, getpass, yaml
from netmiko import ConnectHandler

user = os.environ.get("NET_USER") or input("Utilisateur SSH: ")
pwd = os.environ.get("NET_PASS") or getpass.getpass("Mot de passe: ")
secret = os.environ.get("NET_ENABLE", pwd)
inv = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "inventory.yaml")))
out = os.path.join("backups", datetime.date.today().isoformat())
os.makedirs(out, exist_ok=True)

for d in inv["devices"]:
    try:
        conn = ConnectHandler(device_type=d["type"], host=d["host"],
                              username=user, password=pwd, secret=secret, timeout=15)
        conn.enable()
        cfg = conn.send_command("show running-config")
        conn.disconnect()
        with open(os.path.join(out, f'{d["name"]}.cfg'), "w") as f:
            f.write(cfg)
        print(f'[OK]   {d["name"]}')
    except Exception as e:
        print(f'[FAIL] {d["name"]}: {e}', file=sys.stderr)
