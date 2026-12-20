# 23. Runbooks, gestion de changement & incident
[⬅ Sommaire](../README.md)

Templates dans [`../templates/`](../templates/) : [change-request](../templates/change-request.md) · [incident-report](../templates/incident-report.md) · [ip-plan.csv](../templates/ip-plan.csv) · [vlan-plan.csv](../templates/vlan-plan.csv) · [inventory.csv](../templates/inventory.csv).

## Réponse à incident (6 étapes)
1. **Préparation** : logs, sauvegardes, contacts, runbooks.
2. **Détection** : alerte SIEM / utilisateur.
3. **Confinement** : isoler (shutdown port, ACL, VLAN quarantaine).
4. **Éradication** : supprimer la cause.
5. **Récupération** : restaurer, surveiller.
6. **Retour d'expérience** : rapport, correctifs.

### Commandes de confinement rapides
```
interface fa0/5
 shutdown                                  ! isoler un poste
vlan 666
 name QUARANTAINE
interface fa0/5
 switchport access vlan 666                ! quarantaine
ip access-list extended BLOCK
 deny ip host 10.10.30.55 any log
 permit ip any any
show mac address-table address aaaa.bbbb.cccc    ! retrouver le port
show ip arp | include 10.10.30.55
```

## Gestion de changement
Demande → analyse d'impact → test en labo → validation → fenêtre de maintenance → sauvegarde → application → vérification → retour arrière si KO.

## Plan de reprise (DR)
| Panne | Action |
|-------|--------|
| Switch d'accès HS | Remplacer, restaurer `ACC-SW1.txt`, rebrancher |
| Cœur HS | HSRP bascule ; remplacer ; vérifier `show standby brief` |
| ASA HS | Restaurer `FW-ASA.txt` ; (prod : paire HA) |
| Lien FAI HS | Route secondaire / 2e FAI (voir [dual-homed](04-topologies.md#dual-homed)) |
| Config corrompue | `copy tftp running-config` |

## Mot de passe perdu (routeur, labo)
Reboot → `Ctrl+Break` (ROMMON) → `confreg 0x2142` → `reset` → `enable` → `copy start run` → changer le secret → `config-register 0x2102` → `wr`.
