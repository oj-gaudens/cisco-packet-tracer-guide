#!/usr/bin/env python3
"""Usage: push_config.py <fichier.txt> <ip>   — envoie un fichier de commandes en SSH."""
import os, sys, getpass
from netmiko import ConnectHandler

if len(sys.argv) != 3:
    sys.exit("Usage: push_config.py <fichier.txt> <ip>")
path, host = sys.argv[1], sys.argv[2]
user = os.environ.get("NET_USER") or input("Utilisateur SSH: ")
pwd = os.environ.get("NET_PASS") or getpass.getpass("Mot de passe: ")
cmds = [l.rstrip() for l in open(path) if l.strip() and not l.lstrip().startswith("!")]
# retirer les commandes de fin / non pertinentes
cmds = [c for c in cmds if c.strip() not in ("end", "wr")]
conn = ConnectHandler(device_type="cisco_ios", host=host, username=user,
                      password=pwd, secret=pwd, timeout=20)
conn.enable()
print(conn.send_config_set(cmds))
conn.save_config()
conn.disconnect()
