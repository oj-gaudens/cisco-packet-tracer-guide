# 1. Bases du CLI Cisco
[⬅ Sommaire](../README.md)

## Modes
```
Switch>                    ! User EXEC
Switch> enable
Switch#                    ! Privileged EXEC
Switch# configure terminal
Switch(config)#            ! Global config
Switch(config)# interface fa0/1
Switch(config-if)#         ! Interface
Switch(config)# line console 0
Switch(config-line)#       ! Ligne
Switch(config)# router ospf 1
Switch(config-router)#     ! Routage
Switch(config)# ip dhcp pool LAN
Switch(dhcp-config)#       ! Pool DHCP
Switch(config)# vlan 10
Switch(config-vlan)#       ! VLAN
```
Remonter : `exit` (un niveau) · `end` ou `Ctrl+Z` (retour à `#`).

## Navigation / aide
```
?                    ! aide contextuelle
sh?                  ! commandes commençant par sh
show ?               ! sous-commandes
Tab                  ! autocomplétion
Ctrl+C / Ctrl+Z      ! interrompre / quitter config
terminal length 0    ! pas de pagination
do show run          ! show depuis un mode config
no <commande>        ! annule une commande
```

## Config de base (routeur ou switch)
```
enable
configure terminal
hostname R1
no ip domain-lookup
enable secret Cisco123
service password-encryption
banner motd # Acces reserve #
line console 0
 password cisco
 login
 logging synchronous
 exec-timeout 10 0
line vty 0 15
 password cisco
 login
 transport input ssh telnet
end
```

## Sauvegarde / restauration
```
copy running-config startup-config      ! sauvegarder (ou: wr)
copy startup-config running-config
copy running-config tftp:
copy tftp: running-config
erase startup-config
reload
show running-config
show startup-config
show version
show flash:
```

## Horloge / logs
```
clock set 14:30:00 20 December 2026
show clock
logging host 192.168.1.50
service timestamps log datetime msec
```
