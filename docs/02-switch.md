# 2. Commandes Switch
[⬅ Sommaire](../README.md)

Sections : [Base](#base) · [VLAN](#vlan) · [Trunk](#trunk) · [VTP](#vtp) · [STP](#stp) · [EtherChannel](#etherchannel) · [Port-security](#port-security) · [Snooping/DAI](#snooping) · [L3](#l3)

<a id="base"></a>
## Config de base + IP de management
```
interface vlan 1
 ip address 192.168.1.2 255.255.255.0
 no shutdown
ip default-gateway 192.168.1.1
interface range fa0/1 - 24
 description Acces utilisateurs
 speed auto
 duplex auto
show ip interface brief
show interfaces status
show mac address-table
clear mac address-table dynamic
```

<a id="vlan"></a>
## VLAN
```
vlan 10
 name VENTES
vlan 20
 name COMPTA
vlan 99
 name MGMT
vlan 999
 name BLACKHOLE
interface range fa0/1 - 10
 switchport mode access
 switchport access vlan 10
interface range fa0/11 - 20
 switchport mode access
 switchport access vlan 20
interface fa0/24
 switchport voice vlan 150
show vlan brief
show vlan id 10
no vlan 10
```

<a id="trunk"></a>
## Trunk 802.1Q
```
interface gig0/1
 switchport trunk encapsulation dot1q   ! (si supporté)
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,99
 switchport nonegotiate
show interfaces trunk
show interfaces gig0/1 switchport
```

<a id="vtp"></a>
## VTP
```
vtp mode server          ! server | client | transparent
vtp domain MONDOMAINE
vtp password vtp123
vtp version 2
show vtp status
```

<a id="stp"></a>
## Spanning Tree
```
spanning-tree mode rapid-pvst
spanning-tree vlan 1,10,20 root primary
spanning-tree vlan 10 root secondary
spanning-tree vlan 10 priority 4096
interface fa0/1
 spanning-tree portfast
 spanning-tree bpduguard enable
interface gig0/1
 spanning-tree guard root
 spanning-tree cost 10
spanning-tree portfast default
spanning-tree portfast bpduguard default
show spanning-tree
show spanning-tree vlan 10
show spanning-tree summary
```

<a id="etherchannel"></a>
## EtherChannel (agrégation)
```
! LACP (standard)
interface range gig0/1 - 2
 channel-group 1 mode active
! PAgP (Cisco)
interface range gig0/1 - 2
 channel-group 2 mode desirable
! Statique
interface range gig0/3 - 4
 channel-group 3 mode on
interface port-channel 1
 switchport mode trunk
 switchport trunk allowed vlan 10,20
show etherchannel summary
show interfaces port-channel 1
```

<a id="port-security"></a>
## Port-security
```
interface fa0/1
 switchport mode access
 switchport port-security
 switchport port-security maximum 2
 switchport port-security mac-address sticky
 switchport port-security violation shutdown   ! protect | restrict | shutdown
show port-security
show port-security interface fa0/1
! Réactiver un port err-disabled:
interface fa0/1
 shutdown
 no shutdown
errdisable recovery cause psecure-violation
errdisable recovery interval 60
```
Désactiver les ports inutilisés :
```
interface range fa0/15 - 24
 shutdown
 switchport access vlan 999
```

<a id="snooping"></a>
## DHCP Snooping, DAI, IP Source Guard
```
ip dhcp snooping
ip dhcp snooping vlan 10,20
interface gig0/1
 ip dhcp snooping trust
interface range fa0/1 - 20
 ip dhcp snooping limit rate 15
ip arp inspection vlan 10,20
interface gig0/1
 ip arp inspection trust
interface fa0/1
 ip verify source
show ip dhcp snooping binding
show ip arp inspection
```
Autres protections : `storm-control broadcast level 20` · `switchport protected` · `spanning-tree bpduguard enable`.

<a id="l3"></a>
## Switch Layer 3 (SVI + routage inter-VLAN)
```
ip routing
interface vlan 10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
interface vlan 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
interface gig0/24
 no switchport
 ip address 10.0.0.2 255.255.255.252
ip route 0.0.0.0 0.0.0.0 10.0.0.1
show ip route
```

## CDP / LLDP
```
cdp run
lldp run
show cdp neighbors detail
show lldp neighbors
no cdp enable        ! sur une interface vers l'extérieur
```
