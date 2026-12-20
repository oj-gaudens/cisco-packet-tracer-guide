#!/usr/bin/env python3
"""Audit rapide : vérifie quelques points de durcissement sur chaque équipement."""
import os, getpass, yaml
from netmiko import ConnectHandler

CHECKS = [
    ("SSH v2",              "show ip ssh",            "version 2"),
    ("mots de passe chiffrés", "show run | include service password-encryption", "password-encryption"),
    ("telnet désactivé",    "show run | section line vty", "transport input ssh"),
    ("HTTP désactivé",      "show run | include ip http server", None),
    ("syslog configuré",    "show run | include logging host", "logging host"),
    ("NTP configuré",       "show run | include ntp server", "ntp server"),
]
user = os.environ.get("NET_USER") or input("Utilisateur SSH: ")
pwd = os.environ.get("NET_PASS") or getpass.getpass("Mot de passe: ")
inv = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "inventory.yaml")))
for d in inv["devices"]:
    print(f'\n== {d["name"]} ==')
    try:
        c = ConnectHandler(device_type=d["type"], host=d["host"], username=user, password=pwd, secret=pwd, timeout=15)
        c.enable()
        for label, cmd, expect in CHECKS:
            out = c.send_command(cmd)
            ok = (expect in out) if expect else ("no ip http server" in c.send_command("show run | include http"))
            print(f'  [{"OK" if ok else "!!"}] {label}')
        c.disconnect()
    except Exception as e:
        print("  [FAIL]", e)
