# 18. Automatisation & sauvegardes
[⬅ Sommaire](../README.md)

Scripts dans [`../scripts/`](../scripts/) : sauvegarde des configs, envoi de config, vérification, playbook Ansible, inventaire.

## Prérequis (sur ta machine Kali/Ubuntu/Windows)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r scripts/requirements.txt
```
SSH doit être actif sur les équipements (voir [hardening](14-securite-hardening.md)).

## Utilisation
```bash
# 1) renseigner scripts/inventory.yaml
python3 scripts/backup_configs.py          # sauvegarde tous les équipements dans backups/
python3 scripts/push_config.py configs/ACC-SW1.txt 10.10.99.11
python3 scripts/audit.py                   # audit rapide de conformité
ansible-playbook -i scripts/hosts.ini scripts/backup.yml
```

## Sauvegarde sans script
```
copy running-config tftp://10.10.40.20/CORE-SW1-2026-12-20.cfg
archive config
```

## Bonnes pratiques
- Sauvegarde automatique quotidienne, versionnée dans Git (**sans mots de passe**).
- Une demande de changement avant toute modification ([template](../templates/change-request.md)).
- Test en labo avant production.
