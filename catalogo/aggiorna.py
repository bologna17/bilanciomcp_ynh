#!/usr/bin/env python3
"""
Rigenera il catalogo YunoHost di questo pacchetto (catalogo/v3/apps.json).

Il catalogo dice a YunoHost qual è l'ultima versione del pacchetto e a quale commit si trova:
così la webadmin mostra il pulsante "Aggiorna" quando esce una versione nuova.

Uso, dopo aver fatto il commit delle modifiche al pacchetto (versione aggiornata in manifest.toml):
    python3 catalogo/aggiorna.py
    git add catalogo && git commit -m "catalogo: versione X"

Il catalogo punta al commit corrente (HEAD), che deve contenere tutto il pacchetto: lo script si
ferma se ci sono modifiche non committate fuori dalla cartella catalogo/.
Serve Python 3.11 o successivo.
"""

import hashlib
import json
import pathlib
import subprocess
import sys
import tomllib

RADICE = pathlib.Path(__file__).resolve().parent.parent
CATALOGO = RADICE / 'catalogo' / 'v3'
REPOSITORY = 'https://github.com/bologna17/bilanciomcp_ynh'
RAMO = 'main'

# Il pacchetto si dichiara "funzionante" e di livello 6: YunoHost propone gli aggiornamenti
# solo per le app con stato "working" e livello almeno 5
LIVELLO = 6
CATEGORIA = 'productivity_and_management'


def git(*argomenti: str) -> str:
    return subprocess.run(['git', '-C', str(RADICE), *argomenti], check=True,
                          capture_output=True, text=True).stdout.strip()


def main():
    stato = subprocess.run(['git', '-C', str(RADICE), 'status', '--porcelain'], check=True,
                           capture_output=True, text=True).stdout
    modifiche = [r for r in stato.splitlines() if not r[3:].startswith('catalogo/')]
    if modifiche:
        sys.exit('Ci sono modifiche non committate al pacchetto:\n' + '\n'.join(modifiche)
                 + '\nFai prima il commit: il catalogo deve puntare a un commit che le contiene.')

    manifest = tomllib.loads(git('show', 'HEAD:manifest.toml'))
    revisione = git('rev-parse', 'HEAD')
    data_commit = int(git('log', '-1', '--format=%ct', 'HEAD'))

    loghi = sorted((CATALOGO / 'logos').glob('*.png'))
    if len(loghi) != 1:
        sys.exit('In catalogo/v3/logos deve esserci un solo logo PNG')
    logo_hash = hashlib.sha256(loghi[0].read_bytes()).hexdigest()
    if loghi[0].stem != logo_hash:
        sys.exit(f'Il logo deve chiamarsi {logo_hash}.png (sha256 del contenuto)')

    file_catalogo = CATALOGO / 'apps.json'
    precedente = json.loads(file_catalogo.read_text()) if file_catalogo.exists() else {}
    voce_precedente = precedente.get('apps', {}).get(manifest['id'], {})

    voce = {
        'id': manifest['id'],
        'git': {'url': REPOSITORY, 'branch': RAMO, 'revision': revisione},
        'manifest': {
            chiave: manifest[chiave]
            for chiave in ('id', 'name', 'description', 'version', 'maintainers', 'packaging_format',
                           'upstream', 'integration')
        },
        'state': 'working',
        'level': LIVELLO,
        'category': CATEGORIA,
        'subtags': [],
        'antifeatures': [],
        'potential_alternative_to': [],
        'featured': False,
        'high_quality': False,
        'maintained': True,
        'logo_hash': logo_hash,
        'added_in_catalog': voce_precedente.get('added_in_catalog', data_commit),
        'lastUpdate': data_commit,
    }
    # Indice delle vulnerabilità: YunoHost lo legge nella diagnosi (alle 7 e alle 19) e, per le
    # versioni installate più vecchie di fixed_in_version, segnala il problema nella webadmin e
    # per email agli amministratori. Le voci si aggiungono a mano in apps.json, per esempio:
    #   {"date": "2027-01-15", "title": "...", "more_infos": ["https://..."],
    #    "fixed_in_version": "0.2.1~ynh1", "level": "danger"}   (oppure "warning")
    # Lo script le conserva. Senza indice YunoHost avvisa che il catalogo ne è privo.
    sicurezza = precedente.get('security') or {}
    sicurezza = {'version': 1, 'apps': sicurezza.get('apps', {}), 'system': sicurezza.get('system', {})}
    # Categorie e antifeature restano vuote: YunoHost le unisce a quelle del catalogo ufficiale
    catalogo = {'apps': {manifest['id']: voce}, 'categories': [], 'antifeatures': [], 'security': sicurezza}
    file_catalogo.write_text(json.dumps(catalogo, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
    print(f'Catalogo aggiornato: {manifest["id"]} {manifest["version"]} al commit {revisione[:7]}')


if __name__ == '__main__':
    main()
