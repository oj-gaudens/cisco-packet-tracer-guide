#!/usr/bin/env python3
"""Génère les configs (switch + routeur router-on-a-stick + DHCP) depuis un fichier YAML.
Usage : python3 scripts/gen_config.py systemes/exemple-pme.yaml [dossier_sortie]"""
import sys, os, ipaddress, yaml

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cfg = yaml.safe_load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else "generated"
    os.makedirs(out, exist_ok=True)
    vlans = cfg["vlans"]
    sw, rt = [], []

    # --- Switch ---
    sw += [f"hostname {cfg['switch']}", "no ip domain-lookup"]
    for v in vlans:
        sw += [f"vlan {v['id']}", f" name {v['name']}"]
    sw += ["vlan 999", " name BLACKHOLE",
           f"interface {cfg['trunk_port_switch']}", " description TRUNK-ROUTEUR",
           " switchport mode trunk", " switchport trunk native vlan 999"]
    for v in vlans:
        for rng in v.get("ports", []):
            sw += [f"interface range {rng}", " switchport mode access",
                   f" switchport access vlan {v['id']}", " spanning-tree portfast",
                   " spanning-tree bpduguard enable", " switchport port-security",
                   " switchport port-security maximum 2",
                   " switchport port-security mac-address sticky"]
    sw += ["end", "wr"]

    # --- Routeur ---
    rt += [f"hostname {cfg['router']}", "no ip domain-lookup",
           f"interface {cfg['trunk_port_router']}", " no shutdown"]
    for v in vlans:
        net = ipaddress.ip_network(v["network"])
        gw = v.get("gw") or str(next(net.hosts()))
        rt += [f"interface {cfg['trunk_port_router']}.{v['id']}",
               f" encapsulation dot1Q {v['id']}",
               f" ip address {gw} {net.netmask}"]
        if cfg.get("nat"):
            rt += [" ip nat inside"]
    for v in vlans:
        if v.get("dhcp", True) and v["name"].upper() != "MGMT":
            net = ipaddress.ip_network(v["network"])
            gw = v.get("gw") or str(next(net.hosts()))
            first = list(net.hosts())[0]
            rt += [f"ip dhcp excluded-address {first} {list(net.hosts())[19]}",
                   f"ip dhcp pool {v['name']}", f" network {net.network_address} {net.netmask}",
                   f" default-router {gw}", f" dns-server {cfg.get('dns','8.8.8.8')}"]
    if cfg.get("nat"):
        n = cfg["nat"]
        rt += [f"interface {n['outside_if']}", f" ip address {n['outside_ip']} {n['outside_mask']}",
               " ip nat outside", " no shutdown",
               "access-list 1 permit any",
               f"ip nat inside source list 1 interface {n['outside_if']} overload",
               f"ip route 0.0.0.0 0.0.0.0 {n['next_hop']}"]
    rt += ["end", "wr"]

    for name, lines in ((cfg["switch"], sw), (cfg["router"], rt)):
        p = os.path.join(out, f"{name}.txt")
        open(p, "w").write("\n".join(lines) + "\n")
        print("écrit :", p)

if __name__ == "__main__":
    main()
