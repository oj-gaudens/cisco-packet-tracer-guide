# 10. Dépannage
[⬅ Sommaire](../README.md)

## Méthode OSI
1) Câble/port (L1) → 2) VLAN/MAC/STP (L2) → 3) IP/route (L3) → 4) ACL/NAT (L4) → 5) DNS/service (L7).

## show essentiels
```
show ip interface brief
show interfaces
show running-config | section ospf
show ip route
show arp
show mac address-table
show vlan brief
show interfaces trunk
show spanning-tree
show cdp neighbors
show access-lists
show ip nat translations
show ip protocols
show logging
```
Filtres : `| include`, `| begin`, `| section`, `| exclude`.

## Tests
```
ping 192.168.1.1
ping 8.8.8.8 source gig0/0
traceroute 8.8.8.8
telnet 10.0.0.2 80
nslookup www.monsite.com        ! sur PC
ipconfig /all                   ! sur PC (Command Prompt)
```

## Debug (à couper après !)
```
debug ip icmp
debug ip packet
debug ip ospf adj
debug ip nat
undebug all
```

## Pannes classiques
| Symptôme | Cause probable |
|----------|----------------|
| Interface `administratively down` | `no shutdown` oublié |
| `up/down` série | clock rate absent / encapsulation différente |
| Pas de voisin OSPF | mêmes hello/dead, area, masque, auth |
| PC n'obtient pas d'IP | DHCP pool, VLAN, `ip helper-address` |
| Inter-VLAN KO | trunk, sous-interface, `encapsulation dot1Q` |
| Internet KO | route par défaut, NAT inside/outside, ACL |
| Port `err-disabled` | port-security / BPDU guard → `shutdown`/`no shutdown` |
| Ping 1er paquet perdu | ARP normal |

## Récupération mot de passe / reset
```
erase startup-config
delete vlan.dat
reload
```
