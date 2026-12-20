# 15. Supervision & SOC
[⬅ Sommaire](../README.md)

[Syslog](#syslog) · [NTP](#ntp) · [NetFlow](#netflow) · [SPAN](#span) · [IP SLA](#ipsla) · [IDS/IPS](#ids) · [Détection](#detection) · [Rôles SOC](#roles)

<a id="syslog"></a>
## Syslog centralisé
```
logging host 10.10.80.10
logging trap informational        ! niveaux 0-7 (emergencies → debugging)
logging source-interface loopback0
logging buffered 64000
service timestamps log datetime msec
show logging
```
Niveaux : 0 emergencies · 1 alerts · 2 critical · 3 errors · 4 warnings · 5 notifications · 6 informational · 7 debugging.
Packet Tracer : serveur SYSLOG → *Services > SYSLOG > On*.

<a id="ntp"></a>
## NTP (heures synchronisées = logs corrélables)
```
ntp server 10.10.40.12
ntp authentication-key 1 md5 NtpKey#1
ntp authenticate
ntp trusted-key 1
show ntp status
show ntp associations
```
Serveur NTP central (routeur maître de lab) : `ntp master 3`.

<a id="netflow"></a>
## NetFlow (flux réseau)
```
ip flow-export destination 10.10.80.10 2055
ip flow-export version 9
interface gig0/0
 ip flow ingress
 ip flow egress
show ip cache flow
```

<a id="span"></a>
## SPAN (miroir de port pour sonde IDS)
```
monitor session 1 source interface gig0/1 both
monitor session 1 destination interface fa0/20
show monitor session 1
```

<a id="ipsla"></a>
## IP SLA (surveiller la disponibilité)
```
ip sla 10
 icmp-echo 8.8.8.8 source-interface gig0/0
 frequency 10
ip sla schedule 10 life forever start-time now
track 10 ip sla 10 reachability
show ip sla statistics
```

<a id="ids"></a>
## IDS / IPS : où les placer
```
Internet → [Routeur] → [ASA] → (sonde IPS inline) → CORE
                         │
                         └─ DMZ ← sonde IDS (SPAN)
```
- **IDS** : écoute (SPAN/TAP), alerte. **IPS** : en ligne, bloque.
- Outils réels pour ton labo : Suricata, Snort, Zeek (détection) · Wazuh, Security Onion, ELK/OpenSearch (SIEM) · Grafana + Prometheus (métriques) · LibreNMS/Zabbix (supervision).
- Exemple Suricata (Linux) : `sudo apt install suricata && sudo suricata -c /etc/suricata/suricata.yaml -i eth0`.

<a id="detection"></a>
## Que surveiller (cas d'usage de détection)
| Événement | Source de log | Alerte |
|-----------|---------------|--------|
| Échecs de connexion répétés | VTY / AAA | > 5 en 1 min |
| Port `err-disabled` | switch | immédiat |
| Changement de config | `archive log config` | hors fenêtre de changement |
| Nouveau MAC sur port sécurisé | port-security | violation |
| Scan de ports vers la DMZ | ASA / NetFlow | > N destinations |
| DHCP non autorisé | DHCP snooping | immédiat |
| Tunnel VPN down | EDGE/BR | immédiat |
| Pic de trafic sortant | NetFlow | > seuil |

<a id="roles"></a>
## Rôles (équipe cyber d'une entreprise)
| Rôle | Mission |
|------|---------|
| Admin réseau | Config, disponibilité |
| Analyste SOC N1/N2/N3 | Tri, analyse, investigation des alertes |
| Ingénieur sécurité | Pare-feu, IDS/IPS, durcissement |
| Pentester / Red team | Tests offensifs autorisés |
| Blue team | Défense, détection |
| RSSI | Stratégie, conformité |
| DPO | Données personnelles (RGPD) |
