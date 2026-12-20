# 7. WAN & VPN
[⬅ Sommaire](../README.md)

## PPP + CHAP
```
! R1
username R2 password cisco123
interface serial0/0/0
 encapsulation ppp
 ppp authentication chap
 clock rate 64000
! R2
username R1 password cisco123
interface serial0/0/0
 encapsulation ppp
 ppp authentication chap
show interfaces serial0/0/0
debug ppp authentication
```

## HDLC (défaut série)
```
interface serial0/0/0
 encapsulation hdlc
```

## GRE tunnel
```
! R1
interface tunnel 0
 ip address 172.31.0.1 255.255.255.252
 tunnel source gig0/0
 tunnel destination 198.51.100.2
 tunnel mode gre ip
! R2 (symétrique)
interface tunnel 0
 ip address 172.31.0.2 255.255.255.252
 tunnel source gig0/0
 tunnel destination 203.0.113.1
show interface tunnel 0
```

## VPN IPsec site-à-site
```
! R1
crypto isakmp policy 10
 encryption aes 256
 hash sha
 authentication pre-share
 group 5
 lifetime 86400
crypto isakmp key VPNKEY address 198.51.100.2
crypto ipsec transform-set TS esp-aes 256 esp-sha-hmac
access-list 120 permit ip 192.168.1.0 0.0.0.255 192.168.2.0 0.0.0.255
crypto map CMAP 10 ipsec-isakmp
 set peer 198.51.100.2
 set transform-set TS
 match address 120
interface gig0/1
 crypto map CMAP
! R2 : miroir (peer = 203.0.113.1, ACL inversée)
show crypto isakmp sa
show crypto ipsec sa
```
Penser à exclure le trafic VPN du NAT : `access-list 100 deny ip 192.168.1.0 0.0.0.255 192.168.2.0 0.0.0.255` puis `permit ip ... any` pour la liste NAT.

## BGP (eBGP)
```
router bgp 65001
 bgp router-id 1.1.1.1
 neighbor 198.51.100.2 remote-as 65002
 network 192.168.1.0 mask 255.255.255.0
show ip bgp
show ip bgp summary
```

## Frame Relay (historique)
```
interface serial0/0/0
 encapsulation frame-relay
 frame-relay map ip 10.0.0.2 102 broadcast
show frame-relay map
```

## Redistribution
```
router ospf 1
 redistribute eigrp 100 subnets
router eigrp 100
 redistribute ospf 1 metric 10000 100 255 1 1500
```
