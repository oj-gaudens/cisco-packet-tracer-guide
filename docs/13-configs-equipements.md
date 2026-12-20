# 13. Configs par équipement
[⬅ Sommaire](../README.md)

Toutes les configs de l'architecture [CYBERCORP](12-architecture-entreprise.md) sont dans le dossier [`configs/`](../configs/README.md).

| Équipement | Fichier |
|------------|---------|
| Internet / FAI | [ISP-R.txt](../configs/ISP-R.txt) |
| Routeur de bordure + VPN | [EDGE-R1.txt](../configs/EDGE-R1.txt) |
| Pare-feu ASA | [FW-ASA.txt](../configs/FW-ASA.txt) |
| Cœur 1 (HSRP actif VLAN 10/30/50/70/99) | [CORE-SW1.txt](../configs/CORE-SW1.txt) |
| Cœur 2 (HSRP actif VLAN 20/40/60/80) | [CORE-SW2.txt](../configs/CORE-SW2.txt) |
| Accès (modèle) | [ACC-SW1.txt](../configs/ACC-SW1.txt) |
| Switch DMZ | [DMZ-SW.txt](../configs/DMZ-SW.txt) |
| Routeur agence + VPN | [BR-R1.txt](../configs/BR-R1.txt) |
| Switch agence | [BR-SW1.txt](../configs/BR-SW1.txt) |

## Vérifier après collage
```
show ip interface brief
show vlan brief
show interfaces trunk
show standby brief
show ip ospf neighbor
show ip route
show crypto isakmp sa
show access-lists
```
Sur l'ASA : `show interface ip brief` · `show nat` · `show xlate` · `show access-list` · `show conn`.

## Notes de compatibilité Packet Tracer
- Certaines commandes (HSRP v2, DAI, DHCP snooping, ASA objets, IPsec transport) varient selon la version : si une ligne est refusée, la supprimer ne casse pas le reste.
- Le routage de l'ASA est **statique** (OSPF non fiable sur l'ASA de PT).
- Pour l'IPsec dans PT, utiliser des routeurs 2911 (image avec `securityk9` : `license boot module c2900 technology-package securityk9` puis `reload`).
