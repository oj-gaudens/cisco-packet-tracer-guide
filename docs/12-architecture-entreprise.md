# 12. Architecture d'entreprise complète — CYBERCORP
[⬅ Sommaire](../README.md)

Entreprise fictive **CYBERCORP** : siège (HQ) + agence (Lyon) + Internet simulé. Tout est reproductible dans Packet Tracer, équipement par équipement, avec les configs prêtes dans [`../configs/`](../configs/).

Sections : [Schéma](#schema) · [Équipements](#equipements) · [VLAN](#vlan) · [Adressage](#adressage) · [Matrice de flux](#flux) · [Ordre de construction](#ordre) · [Tests de validation](#tests)

<a id="schema"></a>
## Schéma logique
```
                         INTERNET (simulé)
                 ┌────────── PUBLIC-SRV 8.8.8.8 ─────────┐
                 │                                        │
              [ISP-R]──────────── 192.0.2.0/30 ────────[BR-R1]──[BR-SW1]── PC agence
                 │ 198.51.100.0/30                    (agence Lyon)  VLAN 10/20/50
             [EDGE-R1]  routeur de bordure + tunnel GRE/IPsec
                 │ 203.0.113.0/29  (IP publiques)
              [FW-ASA]  pare-feu : OUTSIDE / INSIDE / DMZ
              /       \
   DMZ 172.16.100.0/24   INSIDE 10.0.0.0/30
   [DMZ-SW]                  │
   WEB  .10              [CORE-SW1]═══════[CORE-SW2]   (L3, HSRP, OSPF)
   DNS  .11                /   \    ╲    ╱   \
   MAIL .12        [ACC-SW1] [ACC-SW2] [ACC-SW3]
                   Direction  Serveurs   Voix + Wi-Fi
                   Compta     SOC        (AP / téléphones)
                   IT/Dev
```
Tout ce qui est « sécurité » est détaillé dans [Hardening](14-securite-hardening.md) et [SOC](15-supervision-soc.md).

<a id="equipements"></a>
## Liste des équipements
| Nom | Modèle Packet Tracer | Rôle | Config |
|-----|---------------------|------|--------|
| ISP-R | Routeur 2911 | Fournisseur d'accès / « Internet » | [ISP-R.txt](../configs/ISP-R.txt) |
| EDGE-R1 | Routeur 2911 | Bordure, VPN GRE/IPsec, anti-spoofing | [EDGE-R1.txt](../configs/EDGE-R1.txt) |
| FW-ASA | ASA 5506-X | Pare-feu, NAT, DMZ | [FW-ASA.txt](../configs/FW-ASA.txt) |
| CORE-SW1 / SW2 | Multilayer 3650-24PS | Cœur L3, HSRP | [CORE-SW1.txt](../configs/CORE-SW1.txt) · [CORE-SW2.txt](../configs/CORE-SW2.txt) |
| ACC-SW1..3 | Switch 2960-24TT | Accès | [ACC-SW1.txt](../configs/ACC-SW1.txt) (modèle pour 2 et 3) |
| DMZ-SW | Switch 2960 | Switch de la DMZ | [DMZ-SW.txt](../configs/DMZ-SW.txt) |
| BR-R1 | Routeur 2911 | Agence : NAT, DHCP, VPN | [BR-R1.txt](../configs/BR-R1.txt) |
| BR-SW1 | Switch 2960 | Accès agence | [BR-SW1.txt](../configs/BR-SW1.txt) |
| Serveurs | Server-PT | DNS, DHCP, WEB, MAIL, SYSLOG, NTP, AAA | [Services](17-services-serveurs.md) |

<a id="vlan"></a>
## Plan de VLAN (HQ)
| VLAN | Nom | Sous-réseau | Passerelle (HSRP) | Rôle |
|------|-----|-------------|-------------------|------|
| 10 | DIRECTION | 10.10.10.0/24 | 10.10.10.1 | Direction |
| 20 | COMPTA | 10.10.20.0/24 | 10.10.20.1 | Administratif / finance |
| 30 | IT-DEV | 10.10.30.0/24 | 10.10.30.1 | Informatique |
| 40 | SERVEURS | 10.10.40.0/24 | 10.10.40.1 | Serveurs internes |
| 50 | VOIX | 10.10.50.0/24 | 10.10.50.1 | Téléphonie IP |
| 60 | WIFI-CORP | 10.10.60.0/24 | 10.10.60.1 | Wi-Fi salariés |
| 70 | WIFI-INVITES | 10.10.70.0/24 | 10.10.70.1 | Wi-Fi invités (Internet seul) |
| 80 | SOC | 10.10.80.0/24 | 10.10.80.1 | Supervision / sécurité |
| 99 | MGMT | 10.10.99.0/24 | 10.10.99.1 | Administration équipements |
| 999 | BLACKHOLE | — | — | Ports inutilisés |

DMZ (hors VLAN du cœur, derrière le pare-feu) : `172.16.100.0/24`.

<a id="adressage"></a>
## Adressage des liens et loopbacks
| Lien | Réseau | Côté A | Côté B |
|------|--------|--------|--------|
| ISP ↔ EDGE-R1 | 198.51.100.0/30 | ISP .1 | EDGE .2 |
| EDGE-R1 ↔ ASA (publics) | 203.0.113.0/29 | EDGE .1 | ASA .2 (web .3 · dns .4 · mail .5) |
| ASA ↔ CORE-SW1 | 10.0.0.0/30 | ASA .1 | CORE1 .2 |
| CORE-SW1 ↔ CORE-SW2 | 10.0.1.0/30 | CORE1 .1 | CORE2 .2 |
| ISP ↔ BR-R1 | 192.0.2.0/30 | ISP .1 | BR .2 |
| Tunnel GRE | 10.255.255.0/30 | EDGE .1 | BR .2 |
| Internet public | 8.8.8.0/24 | ISP .1 | PUBLIC-SRV 8.8.8.8 |
| Agence VLAN 10 / 20 / 50 | 10.20.10.0 / 10.20.20.0 / 10.20.50.0 /24 | BR .1 | postes |
| Loopbacks | 10.255.0.x/32 | EDGE .1 · CORE1 .11 · CORE2 .12 · BR .21 | — |

Serveurs internes (VLAN 40) : DHCP/DNS `10.10.40.10` · AAA (RADIUS/TACACS) `10.10.40.11` · NTP `10.10.40.12`. SOC : Syslog/SIEM `10.10.80.10`.

<a id="flux"></a>
## Matrice de flux (qui peut parler à qui)
| Source ↓ / Dest. → | Internet | DMZ | Serveurs (40) | SOC (80) | MGMT (99) | Autres VLAN |
|---|---|---|---|---|---|---|
| Direction/Compta/IT | ✅ web/DNS | ✅ 80/443/25 | ✅ DNS/DHCP/AAA | ❌ | ❌ | ❌ (sauf IT) |
| IT-DEV | ✅ | ✅ | ✅ | ❌ | ✅ (admin) | ✅ |
| Wi-Fi invités | ✅ web seul | ❌ | ❌ | ❌ | ❌ | ❌ |
| DMZ | ✅ réponses | — | ❌ | ✅ syslog | ❌ | ❌ |
| Internet | — | ✅ 80/443/25/53 | ❌ | ❌ | ❌ | ❌ |
| SOC | ✅ MAJ | ✅ | ✅ | — | ✅ | ✅ (lecture/logs) |

<a id="ordre"></a>
## Ordre de construction dans Packet Tracer
1. Poser les équipements et câbler (droit : PC↔switch, croisé : switch↔switch, routeur↔routeur).
2. Switchs : VLAN + trunks + STP (configs `ACC-SW*`, `CORE-SW*`).
3. Cœur : SVI + HSRP + OSPF.
4. ASA : interfaces, NAT, ACL, DMZ.
5. EDGE-R1 + ISP-R : routage publique, anti-spoofing.
6. Serveurs : IP statiques, services (DNS, WEB, DHCP…).
7. Agence + tunnel VPN.
8. Hardening (AAA, SSH, SNMPv3, syslog, port-security).
9. Tests (section suivante) puis `copy run start` partout.

<a id="tests"></a>
## Tests de validation
| # | Test | Attendu |
|---|------|---------|
| 1 | PC Direction → `ping 10.10.10.1` | OK (passerelle HSRP) |
| 2 | PC IT → `ping 10.10.20.10` | OK (inter-VLAN) |
| 3 | PC Compta → navigateur `www.cybercorp.com` | Site DMZ (via DNS) |
| 4 | PC → `ping 8.8.8.8` | OK (PAT sur l'ASA) |
| 5 | PUBLIC-SRV → `http://203.0.113.3` | Site web de la DMZ |
| 6 | PUBLIC-SRV → ping `10.10.10.10` | ❌ bloqué |
| 7 | Serveur DMZ → ping PC LAN | ❌ bloqué |
| 8 | PC agence → ping `10.10.40.10` | OK via tunnel |
| 9 | Couper CORE-SW1 | Passerelle bascule sur CORE-SW2 (HSRP) |
| 10 | Brancher un PC inconnu sur un port sécurisé | Port `err-disabled` |
