# 🌐 Cisco Packet Tracer — Guide complet des commandes & topologies

Aide-mémoire de **toutes les commandes** routeur / switch / pare-feu et de **toutes les topologies** réseau, avec configs prêtes à copier-coller dans Packet Tracer.

> Chaque lien du sommaire est cliquable et t'amène directement à la section.

---

## 📑 Sommaire principal

| # | Chapitre | Contenu |
|---|----------|---------|
| 1 | [Bases du CLI Cisco](docs/01-bases-cli.md) | Modes, navigation, sauvegarde, mots de passe |
| 2 | [Commandes Switch](docs/02-switch.md) | VLAN, trunk, STP, EtherChannel, sécurité des ports |
| 3 | [Commandes Routeur](docs/03-routeur.md) | Interfaces, routage statique/dynamique, DHCP, NAT, HSRP |
| 4 | [Toutes les topologies](docs/04-topologies.md) | Bus, étoile, anneau, maillée, arbre, hybride… |
| 5 | [DMZ & Pare-feu](docs/05-dmz-firewall.md) | ACL, DMZ, ZBF, ASA |
| 6 | [Web & Internet](docs/06-web-internet.md) | Serveurs HTTP/DNS/DHCP/FTP/Mail, simulation FAI, NAT |
| 7 | [WAN & VPN](docs/07-wan-vpn.md) | PPP, GRE, IPsec, BGP |
| 8 | [IPv6](docs/08-ipv6.md) | Adressage, routage, DHCPv6 |
| 9 | [Wi-Fi](docs/09-wifi.md) | WLC, AP, WPA2 |
| 10 | [Dépannage](docs/10-depannage.md) | show / debug / ping / traceroute |
| 11 | [Aide-mémoire express](docs/11-cheatsheet.md) | Les 60 commandes essentielles |

---

## 🗺️ Sommaire détaillé — accès direct

### Topologies ([chapitre 4](docs/04-topologies.md))
- [Bus](docs/04-topologies.md#bus)
- [Étoile (Star)](docs/04-topologies.md#etoile)
- [Étoile étendue (Extended Star)](docs/04-topologies.md#etoile-etendue)
- [Anneau (Ring)](docs/04-topologies.md#anneau)
- [Double anneau (Dual Ring)](docs/04-topologies.md#double-anneau)
- [Maillée complète (Full Mesh)](docs/04-topologies.md#full-mesh)
- [Maillée partielle (Partial Mesh)](docs/04-topologies.md#partial-mesh)
- [Arbre (Tree)](docs/04-topologies.md#arbre)
- [Point à point](docs/04-topologies.md#point-a-point)
- [Hub-and-Spoke](docs/04-topologies.md#hub-spoke)
- [Daisy chain (en guirlande)](docs/04-topologies.md#daisy-chain)
- [Hybride](docs/04-topologies.md#hybride)
- [Hiérarchique 3 couches (Core/Distribution/Access)](docs/04-topologies.md#3-couches)
- [Collapsed Core (2 couches)](docs/04-topologies.md#collapsed-core)
- [Spine-Leaf](docs/04-topologies.md#spine-leaf)
- [Router-on-a-stick](docs/04-topologies.md#router-on-a-stick)
- [Switch multicouche (SVI)](docs/04-topologies.md#svi)
- [Dual-homed / Redondance FAI](docs/04-topologies.md#dual-homed)
- [Campus multi-sites](docs/04-topologies.md#multi-sites)
- [Bus logique / Ligne (Line)](docs/04-topologies.md#ligne)
- [Cellulaire / Sans fil (Wi-Fi)](docs/04-topologies.md#sans-fil)
- [Topologies imaginaires / exotiques](docs/04-topologies.md#exotiques)
- [Tableau comparatif](docs/04-topologies.md#comparatif)

### Switch ([chapitre 2](docs/02-switch.md))
- [Config de base](docs/02-switch.md#base) · [VLAN](docs/02-switch.md#vlan) · [Trunk](docs/02-switch.md#trunk) · [VTP](docs/02-switch.md#vtp) · [STP](docs/02-switch.md#stp) · [EtherChannel](docs/02-switch.md#etherchannel) · [Port-security](docs/02-switch.md#port-security) · [DHCP snooping / DAI](docs/02-switch.md#snooping) · [Switch L3](docs/02-switch.md#l3)

### Routeur ([chapitre 3](docs/03-routeur.md))
- [Config de base](docs/03-routeur.md#base) · [Routes statiques](docs/03-routeur.md#statique) · [RIP](docs/03-routeur.md#rip) · [EIGRP](docs/03-routeur.md#eigrp) · [OSPF](docs/03-routeur.md#ospf) · [DHCP](docs/03-routeur.md#dhcp) · [NAT/PAT](docs/03-routeur.md#nat) · [HSRP](docs/03-routeur.md#hsrp) · [SSH](docs/03-routeur.md#ssh) · [ACL](docs/03-routeur.md#acl)

### DMZ & pare-feu ([chapitre 5](docs/05-dmz-firewall.md))
- [Schéma DMZ](docs/05-dmz-firewall.md#schema) · [DMZ avec ACL sur routeur](docs/05-dmz-firewall.md#dmz-acl) · [Zone-Based Firewall](docs/05-dmz-firewall.md#zbf) · [Cisco ASA](docs/05-dmz-firewall.md#asa) · [Double pare-feu](docs/05-dmz-firewall.md#double-fw)

### Web & Internet ([chapitre 6](docs/06-web-internet.md))
- [Serveurs](docs/06-web-internet.md#serveurs) · [Simuler Internet](docs/06-web-internet.md#internet) · [NAT vers Internet](docs/06-web-internet.md#nat-internet) · [Publier un site (port forwarding)](docs/06-web-internet.md#publier)

---

## 🚀 Utilisation
1. Ouvre Packet Tracer, construis la topologie voulue.
2. Va dans l'onglet **CLI** de l'équipement.
3. Copie-colle les blocs de commandes (adapte IP / noms).

## 📌 Conventions
- `R1#` = mode privilégié · `R1(config)#` = mode config global · `<...>` = à remplacer.
- Plan d'adressage type : `192.168.X.0/24`, DMZ `172.16.0.0/24`, FAI `203.0.113.0/30`.

## 📜 Licence
MIT — libre d'utilisation.
