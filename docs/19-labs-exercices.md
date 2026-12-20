# 19. Labs & exercices progressifs
[⬅ Sommaire](../README.md)

| # | Lab | Objectif | Validation |
|---|-----|----------|------------|
| 1 | [Étoile simple](#lab1) | 1 switch, 3 PC | ping entre PC |
| 2 | [VLAN + trunk](#lab2) | 2 switchs, 2 VLAN | VLAN isolés |
| 3 | [Inter-VLAN](#lab3) | router-on-a-stick | ping entre VLAN |
| 4 | [OSPF 3 routeurs](#lab4) | routage dynamique | `show ip route` |
| 5 | [DHCP + NAT](#lab5) | sortie Internet | ping 8.8.8.8 |
| 6 | [ACL](#lab6) | filtrer | tests allow/deny |
| 7 | [DMZ](#lab7) | web public | site accessible |
| 8 | [HSRP + STP](#lab8) | redondance | coupure cœur |
| 9 | [VPN site-à-site](#lab9) | GRE/IPsec | ping via tunnel |
| 10 | [Sécurité L2](#lab10) | port-sec, snooping, DAI | attaque bloquée |
| 11 | [Entreprise complète](#lab11) | tout CYBERCORP | 10 tests [du chap. 12](12-architecture-entreprise.md#tests) |
| 12 | [Dépannage](#lab12) | trouver 5 pannes | rapport |

<a id="lab1"></a>**Lab 1** — 1 switch 2960, 3 PC en 192.168.1.0/24. Valider : `ping` croisés, `show mac address-table`.
<a id="lab2"></a>**Lab 2** — 2 switchs reliés en trunk, VLAN 10 et 20. PC même VLAN → OK, VLAN différents → KO. Voir [switch](02-switch.md#vlan).
<a id="lab3"></a>**Lab 3** — Ajouter un routeur avec sous-interfaces. Voir [routeur](03-routeur.md#base).
<a id="lab4"></a>**Lab 4** — 3 routeurs en triangle, OSPF area 0. Couper un lien → le chemin alternatif apparaît. Voir [OSPF](03-routeur.md#ospf).
<a id="lab5"></a>**Lab 5** — Routeur DHCP + PAT + FAI. Voir [NAT](03-routeur.md#nat) et [Internet](06-web-internet.md#internet).
<a id="lab6"></a>**Lab 6** — Bloquer le VLAN Compta vers Direction, autoriser le reste. Voir [ACL](03-routeur.md#acl).
<a id="lab7"></a>**Lab 7** — DMZ ACL puis ASA. Voir [DMZ](05-dmz-firewall.md).
<a id="lab8"></a>**Lab 8** — 2 cœurs, HSRP, RSTP : éteindre CORE-SW1, ping continu. Voir [configs](13-configs-equipements.md).
<a id="lab9"></a>**Lab 9** — Tunnel agence ↔ siège. Voir [WAN/VPN](07-wan-vpn.md).
<a id="lab10"></a>**Lab 10** — Brancher un PC « pirate » sur un port sécurisé, un faux DHCP sur un port non-trust : constater le blocage. Voir [attaques](14-securite-hardening.md#attaques).
<a id="lab11"></a>**Lab 11** — Reconstruire toute l'architecture à partir de [`configs/`](../configs/README.md).
<a id="lab12"></a>**Lab 12** — Un camarade (ou toi) casse 5 choses (VLAN, masque, route, ACL, NAT) ; tu les retrouves avec [le guide de dépannage](10-depannage.md).

## Objectifs de certification
- **CCNA (200-301)** : labs 1 à 9. **CCNP/Security** : 7, 9, 10. **Security+** : 10, 14, 15.
