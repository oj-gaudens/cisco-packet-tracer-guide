# 21. Références : ports, protocoles, distances administratives
[⬅ Sommaire](../README.md)

## Ports courants
| Port | Proto | Service |
|------|-------|---------|
| 20/21 | TCP | FTP |
| 22 | TCP | SSH |
| 23 | TCP | Telnet (à bannir) |
| 25 | TCP | SMTP |
| 53 | UDP/TCP | DNS |
| 67/68 | UDP | DHCP |
| 69 | UDP | TFTP |
| 80 | TCP | HTTP |
| 110 | TCP | POP3 |
| 123 | UDP | NTP |
| 143 | TCP | IMAP |
| 161/162 | UDP | SNMP / traps |
| 389 | TCP | LDAP |
| 443 | TCP | HTTPS |
| 465/587 | TCP | SMTPS / Submission |
| 514 | UDP | Syslog |
| 636 | TCP | LDAPS |
| 1812/1813 | UDP | RADIUS auth/acct |
| 49 | TCP | TACACS+ |
| 500 / 4500 | UDP | IPsec IKE / NAT-T |
| 3389 | TCP | RDP |
| 2055 | UDP | NetFlow |
| 5060/5061 | UDP/TCP | SIP |

## Distances administratives
| Source | AD |
|--------|----|
| Connecté | 0 |
| Statique | 1 |
| eBGP | 20 |
| EIGRP interne | 90 |
| OSPF | 110 |
| RIP | 120 |
| EIGRP externe | 170 |
| iBGP | 200 |

## Protocoles par couche OSI
| Couche | Exemples |
|--------|----------|
| 7 Application | HTTP, DNS, DHCP, SSH, SMTP |
| 6 Présentation | TLS, JPEG |
| 5 Session | NetBIOS, RPC |
| 4 Transport | TCP, UDP |
| 3 Réseau | IP, ICMP, OSPF, routeur |
| 2 Liaison | Ethernet, 802.1Q, STP, switch |
| 1 Physique | câbles, hubs, signaux |

## Types de câbles Packet Tracer
| Liaison | Câble |
|---------|-------|
| PC ↔ Switch/Hub | Droit |
| Switch ↔ Routeur | Droit |
| Switch ↔ Switch | Croisé (ou auto-MDIX) |
| PC ↔ PC / PC ↔ Routeur | Croisé |
| Routeur ↔ Routeur (Ethernet) | Croisé |
| Série | Série DCE (côté `clock rate`) |
| Console | Bleu (PC → console) |

## Standards Wi-Fi
| Norme | Bande | Débit max |
|-------|-------|-----------|
| 802.11n (Wi-Fi 4) | 2,4/5 GHz | 600 Mb/s |
| 802.11ac (Wi-Fi 5) | 5 GHz | 3,4 Gb/s |
| 802.11ax (Wi-Fi 6) | 2,4/5/6 GHz | 9,6 Gb/s |
