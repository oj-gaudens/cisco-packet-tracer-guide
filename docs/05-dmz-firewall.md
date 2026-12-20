# 5. DMZ & Pare-feu
[⬅ Sommaire](../README.md)

[Schéma](#schema) · [DMZ avec ACL](#dmz-acl) · [Zone-Based Firewall](#zbf) · [Cisco ASA](#asa) · [Double pare-feu](#double-fw)

<a id="schema"></a>
## Schéma DMZ (3 pattes)
```
Internet (203.0.113.0/30)
     |
  [ Routeur/Pare-feu ]--- DMZ 172.16.0.0/24 --- Serveur Web 172.16.0.10 / DNS 172.16.0.11
     |
  LAN 192.168.1.0/24 --- PC
```
Règles : LAN → Internet **oui** · LAN → DMZ **oui** · Internet → DMZ **seulement 80/443** · DMZ → LAN **non** · Internet → LAN **non**.

<a id="dmz-acl"></a>
## DMZ avec routeur + ACL (Packet Tracer, 100 % compatible)
```
hostname FW-ROUTER
interface gig0/0
 description LAN
 ip address 192.168.1.1 255.255.255.0
 ip nat inside
 ip access-group LAN-IN in
 no shutdown
interface gig0/1
 description DMZ
 ip address 172.16.0.1 255.255.255.0
 ip nat inside
 ip access-group DMZ-IN in
 no shutdown
interface gig0/2
 description INTERNET
 ip address 203.0.113.1 255.255.255.252
 ip nat outside
 ip access-group INTERNET-IN in
 no shutdown
ip route 0.0.0.0 0.0.0.0 203.0.113.2

! NAT
access-list 1 permit 192.168.1.0 0.0.0.255
ip nat inside source list 1 interface gig0/2 overload
ip nat inside source static 172.16.0.10 203.0.113.1   ! (ou une IP publique dédiée)

! LAN : autorisé partout
ip access-list extended LAN-IN
 permit ip 192.168.1.0 0.0.0.255 any

! DMZ : peut répondre, ne peut PAS joindre le LAN
ip access-list extended DMZ-IN
 permit tcp 172.16.0.0 0.0.0.255 192.168.1.0 0.0.0.255 established
 deny ip 172.16.0.0 0.0.0.255 192.168.1.0 0.0.0.255 log
 permit udp host 172.16.0.11 any eq 53
 permit ip 172.16.0.0 0.0.0.255 any

! INTERNET : seulement web/DNS vers la DMZ + retours
ip access-list extended INTERNET-IN
 permit tcp any host 172.16.0.10 eq 80
 permit tcp any host 172.16.0.10 eq 443
 permit udp any host 172.16.0.11 eq 53
 permit tcp any any established
 permit icmp any any echo-reply
 deny ip any any log
show access-lists
show ip nat translations
```
Tests : PC LAN → `http://172.16.0.10` ✅ · Serveur DMZ → ping PC LAN ❌ · Internet → LAN ❌.

> Astuce Packet Tracer : avec NAT, l'ACL `INTERNET-IN` est évaluée **avant** la traduction entrante → on filtre l'IP **publique** si tu NAT. Adapte en `host 203.0.113.x` si besoin.

<a id="zbf"></a>
## Zone-Based Policy Firewall (IOS)
> Disponible sur les IOS récents ; si Packet Tracer refuse, utilise la version ACL ci-dessus.
```
zone security INSIDE
zone security DMZ
zone security OUTSIDE

class-map type inspect match-any CM-WEB
 match protocol http
 match protocol https
 match protocol dns
class-map type inspect match-any CM-ALL
 match protocol tcp
 match protocol udp
 match protocol icmp

policy-map type inspect PM-IN-OUT
 class type inspect CM-ALL
  inspect
 class class-default
  drop
policy-map type inspect PM-OUT-DMZ
 class type inspect CM-WEB
  inspect
 class class-default
  drop
policy-map type inspect PM-IN-DMZ
 class type inspect CM-ALL
  inspect
 class class-default
  drop

zone-pair security IN-OUT source INSIDE destination OUTSIDE
 service-policy type inspect PM-IN-OUT
zone-pair security OUT-DMZ source OUTSIDE destination DMZ
 service-policy type inspect PM-OUT-DMZ
zone-pair security IN-DMZ source INSIDE destination DMZ
 service-policy type inspect PM-IN-DMZ

interface gig0/0
 zone-member security INSIDE
interface gig0/1
 zone-member security DMZ
interface gig0/2
 zone-member security OUTSIDE
show zone-pair security
show policy-map type inspect zone-pair
```

<a id="asa"></a>
## Cisco ASA 5506-X (Packet Tracer)
```
enable
conf t
hostname ASA1
! Niveaux de sécurité : inside 100 > dmz 50 > outside 0
interface gig1/1
 nameif outside
 security-level 0
 ip address 203.0.113.1 255.255.255.252
 no shutdown
interface gig1/2
 nameif inside
 security-level 100
 ip address 192.168.1.1 255.255.255.0
 no shutdown
interface gig1/3
 nameif dmz
 security-level 50
 ip address 172.16.0.1 255.255.255.0
 no shutdown

route outside 0.0.0.0 0.0.0.0 203.0.113.2

! NAT objets
object network LAN-NET
 subnet 192.168.1.0 255.255.255.0
 nat (inside,outside) dynamic interface
object network WEB-SRV
 host 172.16.0.10
 nat (dmz,outside) static 203.0.113.1 service tcp 80 80

! ACL Internet -> DMZ
access-list OUTSIDE-IN extended permit tcp any host 172.16.0.10 eq 80
access-list OUTSIDE-IN extended permit tcp any host 172.16.0.10 eq 443
access-group OUTSIDE-IN in interface outside

! Inspection
policy-map global_policy
 class inspection_default
  inspect icmp
  inspect http
  inspect dns
service-policy global_policy global

! DHCP + SSH
dhcpd address 192.168.1.50-192.168.1.100 inside
dhcpd dns 8.8.8.8 interface inside
dhcpd enable inside
username admin password Admin123
aaa authentication ssh console LOCAL
crypto key generate rsa modulus 2048
ssh 192.168.1.0 255.255.255.0 inside

show interface ip brief
show nat
show access-list
show xlate
show conn
show running-config
```
> L'ASA bloque par défaut le trafic « bas niveau → haut niveau » : ajoute `access-list` pour autoriser. Ping inside→outside : `inspect icmp`.

<a id="double-fw"></a>
## Double pare-feu (DMZ entre 2 FW)
```
Internet — FW-EXTERNE — DMZ — FW-INTERNE — LAN
```
- FW-EXTERNE : autorise Internet → DMZ (80/443), NAT.
- FW-INTERNE : autorise LAN → DMZ, interdit DMZ → LAN sauf flux précis (ex. `permit tcp host 172.16.0.10 host 192.168.1.50 eq 1433`).
- Routes statiques de chaque côté :
```
! FW-INTERNE
ip route 0.0.0.0 0.0.0.0 172.16.0.1
! FW-EXTERNE
ip route 192.168.1.0 255.255.255.0 172.16.0.2
```

## Bonnes pratiques
- Principe du moindre privilège (deny par défaut).
- Journaliser (`log`) les refus.
- Désactiver `cdp`, `http server`, services inutiles : `no ip http server`.
