#!/usr/bin/env python3
"""One-time configuration of the public website. Run from any directory."""
from pathlib import Path
from datetime import date
from html import escape
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
PAGES = sorted(ROOT.glob('*.html')) + sorted((ROOT / 'it').glob('*.html'))


def required(prompt):
    value = input(prompt).strip()
    if not value or '@@' in value:
        raise SystemExit('Valore mancante o non valido. Nessun file modificato.')
    return value


def main():
    originals = {p: p.read_text(encoding='utf-8') for p in PAGES}
    if not any('@@OWNER@@' in s for s in originals.values()):
        raise SystemExit('Sito già configurato. Per aggiornamenti successivi modifica le pagine HTML direttamente.')
    print('Configurazione Mixtral PRO — i dati inseriti saranno pubblici.')
    owner = required('Nome completo del titolare/sviluppatore: ')
    address = required('Indirizzo professionale/recapito pubblico del titolare: ')
    email = required('Email pubblica per supporto e privacy: ')
    if not re.fullmatch(r'[^\s@<>"?&#/]+@[^\s@<>"?&#/]+\.[^\s@<>"?&#/]+', email):
        raise SystemExit('Email non valida. Nessun file modificato.')
    effective = input(f'Data di efficacia [YYYY-MM-DD, default {date.today()}]: ').strip() or str(date.today())
    try:
        effective = date.fromisoformat(effective).isoformat()
    except ValueError:
        raise SystemExit('Data non valida. Nessun file modificato.')
    print('\nLeggi entrambe le privacy policy e il README prima di confermare.')
    print('Verifica assenza di raccolta dati, analytics e crash reporting, permessi, backup,')
    print('fornitore email, trasferimenti e periodo proposto di 12 mesi per il supporto.')
    if input('Confermi di aver verificato e adeguato i testi alle pratiche effettive? [s/N] ').strip().lower() != 's':
        raise SystemExit('Configurazione annullata. Nessun file modificato.')
    values = {'@@OWNER@@': owner, '@@ADDRESS@@': address, '@@EMAIL@@': email, '@@DATE@@': effective}
    result = {}
    for path, source in originals.items():
        source = source.replace('mailto:@@EMAIL@@', 'mailto:' + escape(quote(email, safe='@.-_+'), quote=True))
        for k, v in values.items():
            source = source.replace(k, escape(v, quote=True))
        source = re.sub(r'<!-- DRAFT START -->.*?<!-- DRAFT END -->', '', source, flags=re.S)
        if re.search(r'@@[A-Z]+@@', source):
            raise SystemExit(f'Segnaposto residuo in {path.name}. Nessun file modificato.')
        result[path] = source
    for path, content in result.items():
        path.write_text(content, encoding='utf-8')
    print('Configurazione completata. Verifica le pagine in locale prima del deploy.')

if __name__ == '__main__':
    main()
