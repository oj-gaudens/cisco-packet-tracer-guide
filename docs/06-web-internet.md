# 6. Web & Internet
[⬅ Sommaire](../README.md)

[Serveurs](#serveurs) · [Simuler Internet](#internet) · [NAT vers Internet](#nat-internet) · [Publier un site](#publier)

<a id="serveurs"></a>
## Serveurs Packet Tracer (onglet *Services*)
| Service | Où | Réglage |
|---------|----|---------|
| HTTP/HTTPS | Services > HTTP | On, éditer `index.html` |
| DNS | Services > DNS | Name `www.monsite.com` → Address `172.16.0.10` → Add |
| DHCP | Services > DHCP | Pool, gateway, DNS, Start IP, Max users → Save |
| FTP | Services > FTP | Créer user + droits |
| Email | Services > EMAIL | Domaine `monsite.com`, créer users |
| TFTP/Syslog/NTP | Services | On |
IP serveur : *Desktop > IP Configuration* (statique, gateway = routeur, DNS = serveur DNS).
Test : PC > *Web Browser* → `http://www.monsite.com`.

<a id="internet"></a>
## Simuler Internet (FAI + serveurs publics)
Construire un « nuage » : 2-3 routeurs FAI + serveur DNS public (8.8.8.8) + site public.
```
! ISP1
hostname ISP1
interface gig0/0
 ip address 203.0.113.2 255.255.255.252   ! vers entreprise
 no shutdown
interface gig0/1
 ip address 8.8.8.1 255.255.255.0         ! réseau "Internet" (serveur DNS 8.8.8.8 → 8.8.8.8 sur serveur)
 no shutdown
ip route 192.168.1.0 255.255.255.0 203.0.113.1
```
Serveur public : IP `8.8.8.8`, gateway `8.8.8.1`, DNS On avec `www.google.com → 8.8.8.8` (ou toute autre entrée).
Plusieurs FAI + BGP :
```
router bgp 65001
 neighbor 198.51.100.2 remote-as 65002
 network 8.8.8.0 mask 255.255.255.0
show ip bgp summary
```

<a id="nat-internet"></a>
## NAT pour sortir sur Internet
```
interface gig0/0
 ip address 192.168.1.1 255.255.255.0
 ip nat inside
interface gig0/1
 ip address 203.0.113.1 255.255.255.252
 ip nat outside
 no shutdown
access-list 1 permit 192.168.1.0 0.0.0.255
ip nat inside source list 1 interface gig0/1 overload
ip route 0.0.0.0 0.0.0.0 203.0.113.2
```
Côté FAI : route de retour (sinon pas de réponse) ou, plus réaliste, le FAI ne connaît que l'IP publique.

<a id="publier"></a>
## Publier un site web (port forwarding)
```
ip nat inside source static tcp 172.16.0.10 80 203.0.113.1 80
ip nat inside source static tcp 172.16.0.10 443 203.0.113.1 443
```
Depuis un PC « Internet » : navigateur → `http://203.0.113.1` ou `http://www.monsite.com` (DNS public).

## Dépannage web
- `ping` serveur OK mais navigateur KO → service HTTP désactivé ou ACL 80/443.
- Nom ne résout pas → DNS du PC mal configuré (`nslookup www.monsite.com`).
- Pas de sortie Internet → NAT inside/outside inversé, route par défaut absente.
