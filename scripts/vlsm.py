#!/usr/bin/env python3
"""Calculateur VLSM.
Usage : python3 scripts/vlsm.py 192.168.10.0/24 A=100 B=50 C=20 P2P1=2
Alloue du plus grand au plus petit besoin, sans chevauchement."""
import sys, math, ipaddress

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    base = ipaddress.ip_network(sys.argv[1], strict=False)
    needs = []
    for a in sys.argv[2:]:
        name, n = a.split("=")
        needs.append((name, int(n)))
    needs.sort(key=lambda x: -x[1])
    cur = int(base.network_address)
    end = int(base.broadcast_address)
    print(f"{'Nom':<12}{'Besoin':>7}  {'Réseau':<20}{'Masque':<17}{'Plage utilisable':<34}{'Broadcast'}")
    for name, hosts in needs:
        bits = max(2, math.ceil(math.log2(hosts + 2)))
        size = 2 ** bits
        if cur % size:                      # alignement sur la taille du bloc
            cur += size - (cur % size)
        if cur + size - 1 > end:
            sys.exit(f"Plus de place pour {name} ({hosts} hôtes) dans {base}")
        net = ipaddress.ip_network((cur, 32 - bits))
        h = list(net.hosts())
        print(f"{name:<12}{hosts:>7}  {str(net):<20}{str(net.netmask):<17}{str(h[0])+' - '+str(h[-1]):<34}{net.broadcast_address}")
        cur += size
    left = end - cur + 1
    print(f"\nAdresses restantes : {max(left,0)}")

if __name__ == "__main__":
    main()
