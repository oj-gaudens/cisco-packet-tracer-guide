# 16. Voix sur IP & QoS
[⬅ Sommaire](../README.md)

## Téléphonie (Packet Tracer : CME sur routeur)
```
! DHCP voix avec option 150
ip dhcp pool VOIX
 network 10.10.50.0 255.255.255.0
 default-router 10.10.50.1
 option 150 ip 10.10.50.5
! Switch : VLAN voix sur le port du téléphone
interface fa0/10
 switchport mode access
 switchport access vlan 30
 switchport voice vlan 50
 mls qos trust cos
! Routeur CME
telephony-service
 max-ephones 10
 max-dn 10
 ip source-address 10.10.50.5 port 2000
 auto assign 1 to 10
ephone-dn 1
 number 1001
ephone-dn 2
 number 1002
show ephone
show telephony-service all
```
Les téléphones démarrent, obtiennent leur config via l'option 150 ; ils sont auto-assignés.

## QoS (prioriser la voix)
```
class-map match-any VOIX
 match ip dscp ef
 match protocol rtp audio
policy-map QOS-WAN
 class VOIX
  priority percent 30
 class class-default
  fair-queue
interface gig0/0
 service-policy output QOS-WAN
! Marquage à l'entrée
class-map match-any SIGNAL
 match protocol sip
policy-map MARQUAGE
 class VOIX
  set dscp ef
show policy-map interface gig0/0
```
Valeurs DSCP : EF 46 (voix) · AF41 34 (visio) · AF31 26 (flux critiques) · CS1 8 (best-effort bas) · 0 (défaut).
