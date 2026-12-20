# 14. Sécurité, hardening & attaques/défenses
[⬅ Sommaire](../README.md)

[Baseline](#baseline) · [AAA](#aaa) · [SNMPv3](#snmp) · [Attaques L2/L3](#attaques) · [802.1X](#dot1x) · [Segmentation](#segmentation) · [Audit](#audit)

<a id="baseline"></a>
## Baseline de durcissement (à appliquer sur TOUS les équipements)
```
no ip domain-lookup
service password-encryption
service timestamps log datetime msec
service timestamps debug datetime msec
enable secret <fort>
security passwords min-length 12
login block-for 120 attempts 3 within 60
banner login # ACCES AUTORISE UNIQUEMENT - Toute activite est journalisee #
no ip http server
no ip http secure-server
no cdp run                      ! ou seulement sur les liens internes
no service pad
no ip source-route
no ip bootp server
no service tcp-small-servers
no service udp-small-servers
ip domain-name cybercorp.local
username admin privilege 15 secret <fort>
crypto key generate rsa modulus 2048
ip ssh version 2
ip ssh time-out 60
ip ssh authentication-retries 2
line con 0
 exec-timeout 5 0
 logging synchronous
line vty 0 15
 login local
 transport input ssh
 exec-timeout 5 0
 access-class 10 in
interface <inutilisée>
 shutdown
 switchport access vlan 999
ntp server 10.10.40.12
ntp authenticate
logging host 10.10.80.10
logging trap informational
archive
 log config
 logging enable
 path flash:backup-
 write-memory
```
Sur les interfaces externes : `no ip redirects` · `no ip unreachables` · `no ip proxy-arp` · `no ip directed-broadcast`.

<a id="aaa"></a>
## AAA (RADIUS / TACACS+)
```
aaa new-model
radius server RAD1
 address ipv4 10.10.40.11 auth-port 1812 acct-port 1813
 key Radius#Key
aaa authentication login default group radius local
aaa authentication enable default group radius enable
aaa authorization exec default group radius local
aaa accounting exec default start-stop group radius
! TACACS+
tacacs server TAC1
 address ipv4 10.10.40.11
 key Tac#Key
aaa authentication login default group tacacs+ local
line console 0
 login authentication default
```
Toujours garder `local` en secours, sinon risque de se verrouiller dehors.
Packet Tracer : *Server > Services > AAA* (clients = routeurs/switchs, avec clé et utilisateurs).

<a id="snmp"></a>
## SNMPv3 (jamais v1/v2c « public »)
```
snmp-server view V-READ iso included
snmp-server group GRP-MON v3 priv read V-READ
snmp-server user monitor GRP-MON v3 auth sha AuthPass#123 priv aes 128 PrivPass#123
snmp-server host 10.10.80.10 version 3 priv monitor
snmp-server enable traps
no snmp-server community public
```

<a id="attaques"></a>
## Attaques courantes et défenses (lab d'apprentissage)
| Attaque | Couche | Principe | Défense (commande) |
|---------|--------|----------|--------------------|
| **CAM overflow / MAC flooding** | L2 | Saturer la table MAC → le switch diffuse tout | `switchport port-security maximum 2` |
| **VLAN hopping (switch spoofing)** | L2 | Négocier un trunk avec DTP | `switchport mode access` + `switchport nonegotiate` |
| **VLAN hopping (double tagging)** | L2 | Exploiter le VLAN natif | VLAN natif inutilisé `native vlan 999` |
| **STP manipulation** | L2 | Devenir racine avec une priorité basse | `spanning-tree bpduguard enable` · `guard root` |
| **DHCP starvation** | L2/L3 | Épuiser le pool | `ip dhcp snooping limit rate 15` + port-security |
| **Rogue DHCP** | L2/L3 | Faux serveur DHCP | `ip dhcp snooping` + `trust` seulement sur les uplinks |
| **ARP spoofing / MITM** | L2/L3 | Empoisonner le cache ARP | `ip arp inspection vlan X` |
| **IP spoofing** | L3 | Falsifier l'IP source | ACL anti-spoof · `ip verify source` · uRPF `ip verify unicast source reachable-via rx` |
| **CDP/LLDP reconnaissance** | L2 | Cartographier le réseau | `no cdp enable` sur les ports externes |
| **Brute force SSH/Telnet** | L7 | Deviner les mots de passe | `login block-for` · SSH seul · ACL VTY |
| **ICMP/Smurf/Flood** | L3 | Déni de service | `no ip directed-broadcast` · rate-limit |
| **Rogue AP** | L2 | Borne pirate | WPA2-Enterprise · 802.1X · WLC |
| **Sniffing** | L2 | Écouter le trafic | Chiffrement (SSH/HTTPS/IPsec) |

> Ces attaques se reproduisent **uniquement dans ton propre labo** (Packet Tracer, VM isolées, GNS3/EVE-NG). Jamais sur un réseau qui n'est pas le tien.

<a id="dot1x"></a>
## 802.1X (authentification des ports)
```
aaa new-model
aaa authentication dot1x default group radius
dot1x system-auth-control
interface fa0/1
 switchport mode access
 authentication port-control auto
 dot1x pae authenticator
 authentication host-mode multi-auth
```

<a id="segmentation"></a>
## Segmentation & moindre privilège
- 1 VLAN par fonction ; inter-VLAN **filtré** (ACL sur SVI ou pare-feu).
- Serveurs, SOC et management : réseaux séparés, accessibles seulement depuis l'IT.
- DMZ : seul le strict nécessaire, aucun flux DMZ→LAN.
- Invités : Internet uniquement ([ACL INVITES-IN](../configs/CORE-SW1.txt)).
- VLAN natif inutilisé, ports vides en VLAN 999 + `shutdown`.
- Private VLAN (serveurs DMZ qui ne doivent pas se parler) :
```
vlan 101
 private-vlan isolated
vlan 100
 private-vlan primary
 private-vlan association 101
interface fa0/1
 switchport mode private-vlan host
 switchport private-vlan host-association 100 101
```

<a id="audit"></a>
## Checklist d'audit rapide
- [ ] Mots de passe chiffrés (`secret`), pas de `password` en clair
- [ ] SSH v2 seul, Telnet désactivé, ACL sur les VTY
- [ ] AAA + compte local de secours
- [ ] SNMPv3 (pas de communauté publique)
- [ ] NTP + syslog centralisé
- [ ] Ports inutilisés coupés, VLAN 999
- [ ] Port-security / DHCP snooping / DAI actifs
- [ ] BPDU guard sur les ports d'accès
- [ ] VLAN natif ≠ 1
- [ ] Services inutiles coupés (HTTP, PAD, small-servers)
- [ ] ACL anti-spoofing en bordure
- [ ] Sauvegarde des configs hors équipement (voir [automatisation](18-automatisation.md))
- [ ] Firmware à jour (hors PT)
