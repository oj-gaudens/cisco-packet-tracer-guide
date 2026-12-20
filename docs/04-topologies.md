# 4. Toutes les topologies réseau
[⬅ Sommaire](../README.md)

**Index cliquable :**
[Bus](#bus) · [Étoile](#etoile) · [Étoile étendue](#etoile-etendue) · [Anneau](#anneau) · [Double anneau](#double-anneau) · [Full mesh](#full-mesh) · [Partial mesh](#partial-mesh) · [Arbre](#arbre) · [Point à point](#point-a-point) · [Hub-and-Spoke](#hub-spoke) · [Daisy chain](#daisy-chain) · [Hybride](#hybride) · [3 couches](#3-couches) · [Collapsed core](#collapsed-core) · [Spine-Leaf](#spine-leaf) · [Router-on-a-stick](#router-on-a-stick) · [SVI](#svi) · [Dual-homed](#dual-homed) · [Multi-sites](#multi-sites) · [Ligne](#ligne) · [Sans fil](#sans-fil) · [Exotiques](#exotiques) · [Comparatif](#comparatif)

> Plan d'adressage utilisé dans les exemples : PC1 = `192.168.1.10`, PC2 = `192.168.1.11`, masque `255.255.255.0`.

---
<a id="bus"></a>
## Bus
Tous les équipements sur un même câble. Dans Packet Tracer : enchaîner des **hubs** (ou switches) en ligne avec câble **coaxial/droit**, PC branchés sur chaque hub.
```
PC1 -- Hub1 -- Hub2 -- Hub3 -- PC3
        |        |
       PC2      PC4
```
Aucune commande IOS (les hubs sont passifs). Côté PC (onglet *Desktop > IP Configuration*) : IP statique.
Test : `ping 192.168.1.11`. Défaut : une collision domain unique, un câble coupé = réseau coupé.

---
<a id="etoile"></a>
## Étoile (Star)
Un switch central, tous les PC branchés dessus.
```
switch
enable
conf t
hostname SW1
interface range fa0/1 - 4
 switchport mode access
 no shutdown
interface vlan 1
 ip address 192.168.1.2 255.255.255.0
 no shutdown
end
wr
```
Câble : **droit** PC→Switch. Test : `ping` entre PC.

---
<a id="etoile-etendue"></a>
## Étoile étendue (Extended Star)
Plusieurs switchs d'accès reliés à un switch central.
```
! SW-CENTRAL
vlan 10
 name LAN
interface range gig0/1 - 2
 switchport mode trunk
! SW-ACCES1 / SW-ACCES2
interface gig0/1
 switchport mode trunk
interface range fa0/1 - 10
 switchport mode access
 switchport access vlan 10
```

---
<a id="anneau"></a>
## Anneau (Ring)
Chaque switch/routeur relié à deux voisins. STP bloque un lien pour éviter la boucle.
```
! Sur SW1, SW2, SW3 (câbles croisés entre switchs de même type)
spanning-tree mode rapid-pvst
interface range gig0/1 - 2
 switchport mode trunk
! SW1 racine
spanning-tree vlan 1 root primary
show spanning-tree
```
Anneau de **routeurs** (OSPF) :
```
router ospf 1
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.31.0 0.0.0.3 area 0
```

---
<a id="double-anneau"></a>
## Double anneau (Dual Ring)
Deux liens redondants entre chaque nœud, regroupés en EtherChannel.
```
interface range gig0/1 - 2
 channel-group 1 mode active
interface port-channel 1
 switchport mode trunk
```

---
<a id="full-mesh"></a>
## Maillée complète (Full Mesh)
Chaque routeur relié à tous les autres : n(n-1)/2 liens. Exemple 3 routeurs :
```
! R1
interface gig0/0
 ip address 10.0.12.1 255.255.255.252
interface gig0/1
 ip address 10.0.13.1 255.255.255.252
router ospf 1
 network 10.0.12.0 0.0.0.3 area 0
 network 10.0.13.0 0.0.0.3 area 0
 network 192.168.1.0 0.0.0.255 area 0
! R2 : 10.0.12.2 / 10.0.23.1  — R3 : 10.0.13.2 / 10.0.23.2 (même logique)
```

---
<a id="partial-mesh"></a>
## Maillée partielle (Partial Mesh)
Mêmes commandes que le full mesh, mais certains liens manquent. OSPF/EIGRP gèrent automatiquement les chemins alternatifs.
```
show ip route
show ip ospf neighbor
```

---
<a id="arbre"></a>
## Arbre (Tree)
Hiérarchie racine → branches. Racine STP = switch du haut.
```
! Racine
spanning-tree vlan 1 root primary
! Branches
spanning-tree portfast        ! sur les ports PC uniquement
```

---
<a id="point-a-point"></a>
## Point à point
Deux routeurs reliés par un lien série ou Ethernet (/30).
```
! R1
interface serial0/0/0
 ip address 10.0.0.1 255.255.255.252
 clock rate 64000
 no shutdown
! R2
interface serial0/0/0
 ip address 10.0.0.2 255.255.255.252
 no shutdown
ip route 192.168.2.0 255.255.255.0 10.0.0.2
```
PPP : voir [WAN](07-wan-vpn.md).

---
<a id="hub-spoke"></a>
## Hub-and-Spoke
Siège (hub) relié à plusieurs agences (spokes).
```
! HUB
interface serial0/0/0
 ip address 10.0.1.1 255.255.255.252
interface serial0/0/1
 ip address 10.0.2.1 255.255.255.252
router eigrp 100
 network 10.0.0.0
 no auto-summary
! SPOKE1
router eigrp 100
 network 10.0.1.0 0.0.0.3
 network 192.168.10.0
 no auto-summary
```
Les spokes communiquent via le hub.

---
<a id="daisy-chain"></a>
## Daisy chain (en guirlande)
Switch1 — Switch2 — Switch3 — Switch4 en série (sans retour).
```
interface gig0/1
 switchport mode trunk
```
Limiter à 3-4 switchs, sinon latence et point de défaillance unique.

---
<a id="hybride"></a>
## Hybride
Combinaison étoile + anneau + arbre. Config = somme des sections précédentes : trunks + STP + OSPF.

---
<a id="3-couches"></a>
## Hiérarchique 3 couches (Core / Distribution / Access)
```
! ACCESS : VLAN + portfast + port-security
interface range fa0/1 - 20
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 spanning-tree bpduguard enable
interface range gig0/1 - 2
 switchport mode trunk
! DISTRIBUTION (L3)
ip routing
interface vlan 10
 ip address 192.168.10.2 255.255.255.0
 standby 10 ip 192.168.10.1
 standby 10 priority 110
 standby 10 preempt
! CORE
router ospf 1
 network 10.0.0.0 0.0.255.255 area 0
```

---
<a id="collapsed-core"></a>
## Collapsed Core (2 couches)
Core + Distribution fusionnés sur des switchs L3.
```
ip routing
interface vlan 10
 ip address 192.168.10.1 255.255.255.0
interface vlan 20
 ip address 192.168.20.1 255.255.255.0
ip route 0.0.0.0 0.0.0.0 203.0.113.2
```

---
<a id="spine-leaf"></a>
## Spine-Leaf
Chaque leaf relié à chaque spine (routage L3 partout).
```
! LEAF1
interface gig0/1
 no switchport
 ip address 10.1.1.1 255.255.255.252
interface gig0/2
 no switchport
 ip address 10.1.2.1 255.255.255.252
router ospf 1
 network 10.1.0.0 0.0.255.255 area 0
 maximum-paths 4
```

---
<a id="router-on-a-stick"></a>
## Router-on-a-stick
Un routeur, un seul lien trunk, sous-interfaces. Voir [chapitre 3](03-routeur.md#base).
```
! Switch
interface gig0/1
 switchport mode trunk
! Routeur
interface gig0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
```

---
<a id="svi"></a>
## Switch multicouche (SVI)
Voir [Switch L3](02-switch.md#l3).

---
<a id="dual-homed"></a>
## Dual-homed / Redondance FAI
Deux liens vers deux FAI, bascule automatique.
```
ip route 0.0.0.0 0.0.0.0 203.0.113.1 1       ! FAI1 principal
ip route 0.0.0.0 0.0.0.0 198.51.100.1 10     ! FAI2 secours
! Suivi (IP SLA)
ip sla 1
 icmp-echo 203.0.113.1
 frequency 5
ip sla schedule 1 life forever start-time now
track 1 ip sla 1 reachability
ip route 0.0.0.0 0.0.0.0 203.0.113.1 track 1
```

---
<a id="multi-sites"></a>
## Campus multi-sites
Chaque site = LAN + routeur ; sites reliés par WAN (OSPF/EIGRP, GRE/IPsec). Voir [WAN & VPN](07-wan-vpn.md).

---
<a id="ligne"></a>
## Ligne (Line)
Équivalent bus logique : A—B—C—D en série, routage statique ou RIP.
```
router rip
 version 2
 no auto-summary
 network 10.0.0.0
```

---
<a id="sans-fil"></a>
## Sans fil (Wi-Fi) / Infrastructure
AP + clients. Voir [Wi-Fi](09-wifi.md).

---
<a id="exotiques"></a>
## Topologies imaginaires / exotiques
Packet Tracer permet tout assembler. Idées :
| Nom | Idée | Config clé |
|-----|------|-----------|
| **Hypercube** | nœuds reliés par dimension (3D) | OSPF area 0 partout |
| **Torus** | grille dont les bords bouclent | RSTP + EtherChannel |
| **Grille (Grid)** | switchs en damier | RSTP, root au centre |
| **Fat tree** | liens plus larges vers le haut | EtherChannel vers le haut |
| **Étoile de routeurs** | un routeur central, pas de switch | une /30 par lien + OSPF |
| **Cascade multi-FAI** | FAI1 → FAI2 → FAI3 → entreprise | route par défaut + BGP |
| **Papillon (Butterfly)** | 2 cœurs croisés vers 4 accès | HSRP + trunks croisés |
| **Œuf-de-serpent (Snake)** | chaîne qui se replie | RSTP |
| **Cluster** | groupes mailés reliés par 1 lien | OSPF multi-area |
| **Étoile à anneau** | switchs d'accès en étoile, cœur en anneau | RSTP + OSPF |
| **Mesh sans fil** | APs reliés entre eux | WLC / LAP |
| **Cloud/Internet simulé** | nuage de routeurs publics | BGP, [chapitre 6](06-web-internet.md#internet) |

Méthode universelle : 1) plan d'adressage, 2) VLAN/trunks, 3) STP, 4) routage (OSPF), 5) sortie Internet (NAT), 6) sécurité (ACL/DMZ).

---
<a id="comparatif"></a>
## Tableau comparatif
| Topologie | Avantage | Inconvénient | Coût |
|-----------|----------|--------------|------|
| Bus | simple | panne unique, collisions | faible |
| Étoile | facile à gérer | switch central = SPOF | moyen |
| Anneau | pas de cœur | une rupture gênante (sans STP) | moyen |
| Full mesh | très redondant | n(n-1)/2 liens | très élevé |
| Partial mesh | compromis | complexité | élevé |
| Arbre | évolutif | racine = SPOF | moyen |
| Hub-and-Spoke | centralisé | hub critique | moyen |
| 3 couches | scalable | cher | élevé |
| Spine-Leaf | latence prévisible | beaucoup de liens | élevé |
