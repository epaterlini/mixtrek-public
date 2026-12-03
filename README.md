# Mixtral PRO — sito pubblico

Microsito statico bilingue per il repository `mixtrek-public`. Nessun framework, npm, database, JavaScript o servizio di analytics. Non richiede una build. La lingua predefinita è inglese; la versione italiana è in `it/`. Le pagine sono navigabili con i link EN/IT.

## 1. Prima della pubblicazione (obbligatorio)

**La privacy policy è una bozza basata su ipotesi, non un audit dell'app o una certificazione legale.** Non caricare i testi in App Store Connect finché non hai verificato quanto segue:

- Nome effettivo dell'app nello store: il sito usa **Mixtral PRO**. Il nome del repository rimane `mixtrek-public`.
- Identità del titolare, recapito professionale appropriato e indirizzo email pubblico effettivamente funzionante (puoi creare una casella dedicata gratuita, senza acquistare un dominio). Non pubblicare un indirizzo privato se non necessario; verifica gli obblighi di identificazione applicabili alla tua attività.
- Controlla `pubspec.yaml`, `pubspec.lock`, SDK nativi e permessi iOS, eventuali manifest privacy e comportamento reale della build di release: assenza di account, analytics, ads, tracking, crash reporting esterno, server dello sviluppatore, raccolta di audio e altri dati personali. Verifica anche protocolli, eventuali accessi Internet, backup, cancellazione e dati memorizzati sul mixer. Aggiorna entrambe le versioni della policy se necessario. I dati elaborati solo sul dispositivo non equivalgono automaticamente a dati raccolti per le etichette Apple; verifica le definizioni Apple.
- Verifica la gestione delle email di assistenza e la relativa informativa: fornitori, eventuali trasferimenti internazionali, basi giuridiche, garanzie e tempi effettivi. La bozza propone 12 mesi dalla risoluzione della richiesta per le email di supporto: adottalo effettivamente oppure modifica il testo in entrambe le lingue.
- Verifica se sono necessarie ulteriori informazioni ai sensi del GDPR o di altre leggi, in particolare sui destinatari, sui trasferimenti, sull'eventuale DPO e sulle modalità di esercizio dei diritti. Se hai un EULA personalizzato, modifica anche `terms.html` in entrambe le lingue. La pagina termini si limita a rimandare alla licenza standard Apple e a dare indicazioni d'uso.
- Le immagini SVG sono illustrazioni originali generiche, non l'icona ufficiale né screenshot reali. Puoi sostituire `assets/icon.svg` e `assets/mixer.svg` con i tuoi asset; se sostituisci l'illustrazione con uno screenshot, aggiorna anche didascalia e testo alternativo in entrambe le homepage.

Dopo aver verificato i testi, dalla cartella estratta esegui:

```bash
python3 configure.py
```

Lo script chiede nome del titolare, recapito pubblico, email e data di efficacia, sostituisce i segnaposto in tutti gli HTML e rimuove i banner di bozza dopo conferma esplicita. Non serve Python sul server. Per modifiche successive, modifica gli HTML direttamente. È possibile configurare manualmente sostituendo `@@OWNER@@`, `@@ADDRESS@@`, `@@EMAIL@@`, `@@DATE@@` e rimuovendo i blocchi `DRAFT START` / `DRAFT END` soltanto dopo le verifiche.

## 2. Anteprima locale

```bash
python3 -m http.server 8000
```

Apri http://localhost:8000/ . Controlla le pagine in entrambe le lingue, i link e l'email. Interrompi il server con Ctrl+C. Non lasciare segnaposto negli HTML.

## 3. Pubblicazione su GitHub Pages

1. Crea su GitHub un repository pubblico chiamato `mixtrek-public` (se già esiste, usa quello).
2. Estrai lo ZIP. Carica i file **contenuti** nella cartella `mixtrek-public` nella root del repository, non la cartella stessa. Ricordati di `.nojekyll`, un file nascosto. Puoi caricare solo le pagine HTML, `assets/`, `it/` e `.nojekyll`; README e script sono facoltativi per il deploy.
3. Vai in **Settings → Pages → Build and deployment**.
4. Seleziona **Deploy from a branch**, ramo **main**, cartella **/ (root)**, quindi **Save**.
5. Dopo il deploy verifica il link pubblicato da GitHub e, se disponibile, attiva **Enforce HTTPS**.

In alternativa, per un repository nuovo e vuoto, dopo la configurazione puoi usare Git da terminale, dalla directory estratta:

```bash
git init -b main
git add .
git commit -m "Publish Mixtral PRO public website"
git remote add origin https://github.com/TUO-USERNAME/mixtrek-public.git
git push -u origin main
```

Se il repository remoto contiene già commit, clonalo e copia i file al suo interno, senza sovrascrivere la cronologia.

## 4. URL per App Store Connect

Sostituisci `TUO-USERNAME` con il tuo account o la tua organizzazione GitHub:

| Campo | Inglese | Italiano |
| --- | --- | --- |
| Marketing URL (facoltativo) | `https://TUO-USERNAME.github.io/mixtrek-public/` | `https://TUO-USERNAME.github.io/mixtrek-public/it/` |
| Privacy Policy URL | `https://TUO-USERNAME.github.io/mixtrek-public/privacy.html` | `https://TUO-USERNAME.github.io/mixtrek-public/it/privacy.html` |
| Support URL | `https://TUO-USERNAME.github.io/mixtrek-public/support.html` | `https://TUO-USERNAME.github.io/mixtrek-public/it/support.html` |
| Terms (pagina informativa) | `https://TUO-USERNAME.github.io/mixtrek-public/terms.html` | `https://TUO-USERNAME.github.io/mixtrek-public/it/terms.html` |

Usa gli URL della lingua corretta nei campi localizzabili; la pagina privacy contiene comunque il link alla seconda lingua. Verifica tutti gli URL in una finestra privata, senza login. Aggiungi un link facilmente accessibile alla privacy anche dentro l'app, per esempio nella schermata About o Settings, e un contatto di supporto. Completa la sezione App Privacy di App Store Connect sulla base del comportamento verificato dell'app e dei suoi SDK: non dichiarare automaticamente Data Not Collected basandoti su questa bozza.

## 5. Riferimenti ufficiali

- Apple App Review Guidelines, sezioni 1.5, 2.1 e 5.1.1: https://developer.apple.com/app-store/review/guidelines/
- Apple App Privacy Details: https://developer.apple.com/app-store/app-privacy-details/
- Apple Standard EULA: https://www.apple.com/legal/internet-services/itunes/dev/stdeula/
- GitHub Pages, configurazione pubblicazione: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- GitHub Pages, trattamento IP: https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages

Il sito non è stato pubblicato automaticamente e non richiede un account GitHub collegato a ChatGPT.
