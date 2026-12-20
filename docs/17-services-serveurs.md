# 17. Services & serveurs
[⬅ Sommaire](../README.md)

[Plan des serveurs](#plan) · [Packet Tracer](#pt) · [Vrai Linux](#linux) · [Active Directory](#ad)

<a id="plan"></a>
## Plan des serveurs CYBERCORP
| Serveur | IP | VLAN/zone | Services |
|---------|----|-----------|----------|
| SRV-DHCP-DNS | 10.10.40.10 | Serveurs | DHCP, DNS interne |
| SRV-AAA | 10.10.40.11 | Serveurs | RADIUS / TACACS+ |
| SRV-NTP | 10.10.40.12 | Serveurs | NTP |
| SRV-SOC | 10.10.80.10 | SOC | Syslog, SNMP, SIEM |
| SRV-WEB | 172.16.100.10 | DMZ | HTTP/HTTPS |
| SRV-DNS-PUB | 172.16.100.11 | DMZ | DNS public |
| SRV-MAIL | 172.16.100.12 | DMZ | SMTP/POP3 |
| PUBLIC-SRV | 8.8.8.8 | Internet | DNS + site public |

<a id="pt"></a>
## Dans Packet Tracer (Server-PT)
**DHCP** (*Services > DHCP*), un pool par VLAN :
| Pool | Gateway | DNS | Start IP | Masque |
|------|---------|-----|----------|--------|
| V10 | 10.10.10.1 | 10.10.40.10 | 10.10.10.20 | 255.255.255.0 |
| V20 | 10.10.20.1 | 10.10.40.10 | 10.10.20.20 | 255.255.255.0 |
| V30 | 10.10.30.1 | 10.10.40.10 | 10.10.30.20 | 255.255.255.0 |
| V60 | 10.10.60.1 | 10.10.40.10 | 10.10.60.20 | 255.255.255.0 |
| V70 | 10.10.70.1 | 8.8.8.8 | 10.10.70.20 | 255.255.255.0 |

**DNS** : `www.cybercorp.com → 203.0.113.3` (public) · `mail.cybercorp.com → 203.0.113.5` · interne `srv-web.cybercorp.local → 172.16.100.10`.
**AAA** : *Services > AAA* → Client (nom, IP, clé) + User (admin/mot de passe).
**SYSLOG / NTP** : *On*. **EMAIL** : domaine `cybercorp.com`, créer 2 utilisateurs, configurer le client mail des PC.

<a id="linux"></a>
## Équivalent réel sous Linux (pour ton homelab)
```bash
# DNS (bind9)
sudo apt install bind9 bind9utils
sudo named-checkconf && sudo systemctl restart bind9
# DHCP
sudo apt install isc-dhcp-server
# Web
sudo apt install nginx && sudo systemctl enable --now nginx
# Syslog central
sudo apt install rsyslog
#   /etc/rsyslog.conf : décommenter module(load="imudp") et input(type="imudp" port="514")
sudo systemctl restart rsyslog
# NTP
sudo apt install chrony
# RADIUS
sudo apt install freeradius
# Pare-feu hôte
sudo ufw default deny incoming && sudo ufw allow 22/tcp && sudo ufw enable
# Docker (stacks)
sudo apt install docker.io docker-compose-v2
```
Idées de stack SOC en Docker : Wazuh, Grafana + Loki, Suricata, Pi-hole (DNS), Uptime Kuma (supervision).

<a id="ad"></a>
## Active Directory (concept entreprise)
- Domaine `cybercorp.local`, contrôleurs de domaine ×2 (VLAN 40), DNS intégré.
- OU : `Direction`, `Compta`, `IT`, `Serveurs`, `Postes`.
- GPO : mots de passe 12+ caractères, verrouillage de session 10 min, pare-feu Windows actif, blocage USB.
- Comptes admin séparés (tiering), LAPS pour l'admin local.
