# 9. Wi-Fi
[⬅ Sommaire](../README.md)

## AP / routeur sans fil (Home Wireless Router)
GUI : *Wireless* → SSID `MonWifi`, sécurité **WPA2-PSK**, clé `motdepasse123`, AES.
Client PC : ajouter module **PT-HOST-NM-1W**, *Config > Wireless0* → SSID + clé.

## Point d'accès Cisco + switch
```
interface fa0/5
 switchport mode access
 switchport access vlan 30
```

## Contrôleur WLC (Packet Tracer)
- WLC : GUI *Controller > Interface* (VLAN dynamique), *WLANs > New* (SSID, WPA2 PSK).
- AP légers (LAP) : trouvent le WLC via DHCP option 43 :
```
ip dhcp pool AP
 network 192.168.100.0 255.255.255.0
 default-router 192.168.100.1
 option 43 ip 192.168.100.10
```
Bonnes pratiques : SSID invité sur VLAN séparé (isolé du LAN), WPA2/WPA3, pas de WEP.
