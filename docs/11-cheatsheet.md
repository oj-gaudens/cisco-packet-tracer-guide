# 11. Aide-mémoire express
[⬅ Sommaire](../README.md)

| Action | Commande |
|--------|----------|
| Mode privilégié | `enable` |
| Config globale | `configure terminal` |
| Nom | `hostname R1` |
| Mot de passe enable | `enable secret X` |
| Sauvegarder | `copy run start` / `wr` |
| IP interface | `ip address A.B.C.D M` + `no shutdown` |
| Route statique | `ip route RES MASQUE NEXTHOP` |
| Route par défaut | `ip route 0.0.0.0 0.0.0.0 NEXTHOP` |
| OSPF | `router ospf 1` + `network X W area 0` |
| EIGRP | `router eigrp 100` + `network X` |
| RIP | `router rip` + `version 2` |
| VLAN | `vlan 10` + `name X` |
| Port access | `switchport mode access` + `switchport access vlan 10` |
| Trunk | `switchport mode trunk` |
| Inter-VLAN | `encapsulation dot1Q 10` |
| DHCP | `ip dhcp pool X` |
| NAT PAT | `ip nat inside source list 1 interface g0/1 overload` |
| ACL | `access-list 110 permit tcp ... eq 80` |
| Appliquer ACL | `ip access-group 110 in` |
| SSH | `crypto key generate rsa` + `transport input ssh` |
| EtherChannel | `channel-group 1 mode active` |
| STP racine | `spanning-tree vlan 1 root primary` |
| Port-security | `switchport port-security` |
| HSRP | `standby 1 ip X` |
| Voir config | `show run` |
| Voir routes | `show ip route` |
| Voir interfaces | `show ip int brief` |
| Debug off | `undebug all` |
