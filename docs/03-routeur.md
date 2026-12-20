# 3. Commandes Routeur
[⬅ Sommaire](../README.md)

Sections : [Base](#base) · [Statique](#statique) · [RIP](#rip) · [EIGRP](#eigrp) · [OSPF](#ospf) · [DHCP](#dhcp) · [NAT](#nat) · [HSRP](#hsrp) · [SSH](#ssh) · [ACL](#acl)

<a id="base"></a>
## Interfaces
```
interface gig0/0
 description LAN
 ip address 192.168.1.1 255.255.255.0
 no shutdown
interface serial0/0/0
 ip address 10.0.0.1 255.255.255.252
 clock rate 64000          ! côté DCE uniquement
 bandwidth 64
 no shutdown
show ip interface brief
show interfaces gig0/0
show controllers serial0/0/0
```
### Router-on-a-stick (sous-interfaces)
```
interface gig0/0
 no shutdown
interface gig0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface gig0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
interface gig0/0.99
 encapsulation dot1Q 99 native
 ip address 192.168.99.1 255.255.255.0
```

<a id="statique"></a>
## Routage statique
```
ip route 192.168.2.0 255.255.255.0 10.0.0.2           ! next-hop
ip route 192.168.3.0 255.255.255.0 serial0/0/0        ! interface
ip route 0.0.0.0 0.0.0.0 203.0.113.2                  ! route par défaut
ip route 192.168.2.0 255.255.255.0 10.0.1.2 150       ! route flottante
show ip route
show ip route static
```

<a id="rip"></a>
## RIP v2
```
router rip
 version 2
 no auto-summary
 network 192.168.1.0
 network 10.0.0.0
 passive-interface gig0/0
 default-information originate
show ip rip database
show ip protocols
```

<a id="eigrp"></a>
## EIGRP
```
router eigrp 100
 eigrp router-id 1.1.1.1
 network 192.168.1.0 0.0.0.255
 network 10.0.0.0 0.0.0.3
 no auto-summary
 passive-interface gig0/0
show ip eigrp neighbors
show ip eigrp topology
```

<a id="ospf"></a>
## OSPF
```
router ospf 1
 router-id 1.1.1.1
 network 192.168.1.0 0.0.0.255 area 0
 network 10.0.0.0 0.0.0.3 area 0
 passive-interface gig0/0
 default-information originate
 auto-cost reference-bandwidth 1000
interface gig0/0
 ip ospf priority 100         ! élection DR
 ip ospf cost 10
 ip ospf hello-interval 5
interface gig0/1
 ip ospf network point-to-point
! Authentification
interface gig0/1
 ip ospf message-digest-key 1 md5 Secret
 ip ospf authentication message-digest
show ip ospf neighbor
show ip ospf interface brief
show ip ospf database
show ip route ospf
```

<a id="dhcp"></a>
## DHCP
```
ip dhcp excluded-address 192.168.1.1 192.168.1.20
ip dhcp pool LAN
 network 192.168.1.0 255.255.255.0
 default-router 192.168.1.1
 dns-server 8.8.8.8
 domain-name lab.local
 lease 7
! Relais DHCP (serveur sur un autre réseau)
interface gig0/0
 ip helper-address 10.0.0.10
show ip dhcp binding
show ip dhcp pool
show ip dhcp conflict
```

<a id="nat"></a>
## NAT / PAT
```
interface gig0/0
 ip nat inside
interface gig0/1
 ip nat outside
! PAT (surcharge) — le plus courant
access-list 1 permit 192.168.0.0 0.0.255.255
ip nat inside source list 1 interface gig0/1 overload
! NAT statique (publier un serveur)
ip nat inside source static 172.16.0.10 203.0.113.10
! Port forwarding
ip nat inside source static tcp 172.16.0.10 80 203.0.113.10 80
! NAT dynamique avec pool
ip nat pool PUB 203.0.113.20 203.0.113.30 netmask 255.255.255.0
ip nat inside source list 1 pool PUB
show ip nat translations
show ip nat statistics
clear ip nat translation *
```

<a id="hsrp"></a>
## HSRP / VRRP / GLBP (redondance passerelle)
```
interface gig0/0
 ip address 192.168.1.2 255.255.255.0
 standby version 2
 standby 1 ip 192.168.1.1
 standby 1 priority 110
 standby 1 preempt
 standby 1 track gig0/1 20
show standby brief
! VRRP
 vrrp 1 ip 192.168.1.1
 vrrp 1 priority 110
! GLBP
 glbp 1 ip 192.168.1.1
```

<a id="ssh"></a>
## SSH
```
hostname R1
ip domain-name lab.local
username admin privilege 15 secret Admin123
crypto key generate rsa modulus 2048
ip ssh version 2
line vty 0 15
 login local
 transport input ssh
 exec-timeout 5 0
login block-for 120 attempts 3 within 60
show ip ssh
```

<a id="acl"></a>
## ACL
```
! Standard (1-99) — près de la destination
access-list 10 permit 192.168.1.0 0.0.0.255
access-list 10 deny any
! Étendue (100-199) — près de la source
access-list 110 permit tcp 192.168.1.0 0.0.0.255 any eq 80
access-list 110 permit tcp 192.168.1.0 0.0.0.255 any eq 443
access-list 110 permit udp any any eq 53
access-list 110 permit icmp any any echo-reply
access-list 110 deny ip any any log
! Nommée
ip access-list extended WEB-ONLY
 permit tcp any host 172.16.0.10 eq 80
 deny ip any any
interface gig0/0
 ip access-group 110 in
! Sur les VTY
line vty 0 15
 access-class 10 in
show access-lists
show ip interface gig0/0 | include access list
```
