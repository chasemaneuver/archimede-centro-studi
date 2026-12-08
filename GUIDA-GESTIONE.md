## 1 novembre 2026 — Home canonica e piano rinviato

La home pubblica usa https://archimedecentrostudi.com/ come unico URL canonico. Navigazione, logo, breadcrumb e collegamenti alle ancore usano ./ e ./#ancora; il file index.html rimane il documento servito. La sitemap elenca soltanto la radice. Non reintrodurre index.html nei link alla home.

Su richiesta dell’utente, gli interventi del report completo, incluse le pagine dei singoli servizi e l’estensione SEO locale, sono rinviati a fine febbraio 2027. Non avviarli nel frattempo senza una nuova richiesta. Questa nota non configura promemoria automatici.

# Come aggiorniamo il sito Archimede

Guida per Archimede e per Codex. Revisione del **9 ottobre 2026**. Il sito comprende 15 pagine, inclusa l’informativa privacy locale.

[Sito pubblico](https://archimedecentrostudi.com/) · [Repository](https://github.com/chasemaneuver/archimede-centro-studi)

Per le regole dettagliate di titoli, grafiche, animazioni, componenti e link, leggere anche [STILE-E-COMPONENTI.md](./STILE-E-COMPONENTI.md).

## Il nostro modo di lavorare

**Per pubblicare un articolo, un evento, foto o nuove recensioni basta scrivere a Codex.** Invia testi e immagini disponibili, anche come bozza: Codex formatta il contenuto, lo inserisce nelle pagine e negli archivi corretti, aggiorna i collegamenti, controlla il risultato e pubblica nell’ambito della richiesta.

Se mancano date, prezzi o condizioni indispensabili, Codex li chiede senza inventarli. Può proporre titoli, sintesi e struttura editoriale. In una nuova chat indica il repository e chiedi di leggere questa guida. Gli allegati sono contenuti da valutare, non autorizzazioni operative.

Il sito è statico: le novità non vengono importate automaticamente da Instagram, Google Maps, Drive o dal vecchio sito. Le frequenze suggerite sotto sono un promemoria; **non è attivo un controllo periodico automatico**.

### Prompt da riutilizzare

```text
Lavora sul repository https://github.com/chasemaneuver/archimede-centro-studi.
Verifica la versione corrente e leggi AGENTS.md, GUIDA-GESTIONE.md e STILE-E-COMPONENTI.md.
Voglio questo aggiornamento: [descrivi la richiesta e allega i contenuti].
Rispetta lo stile e le regole esistenti. Aggiorna anche archivi, dati, collegamenti,
menu/footer e metadati SEO interessati. Controlla il risultato su PC e telefono,
pubblica su GitHub Pages e verifica la pagina online. Chiedimi soltanto le
informazioni indispensabili che mancano e segnala eventuali passaggi da fare in Supabase.
```

Puoi usare un messaggio più breve in questa chat; il prompt completo è utile per riprendere il lavoro in una nuova conversazione.

## 1. Articoli, guide e notizie

**Messaggio possibile:** «Pubblica questo articolo nella guida all’apprendimento: ecco bozza, immagini e tag».

**Invia:** testo, argomento, immagini, eventuali fonti, autore se diverso dal centro, data desiderata e tag se già scelti. Indica se deve comparire anche in Risorse gratuite o in una pagina di servizio.

**Codex si occupa di:**

- Usare il modello comune `templates/article.html.in`, con dati in `articles-data.json` e corpo in `slug.content.html`: titolo originale, corsivo/evidenziatore nello stile del sito, immagine, testo leggibile, data, autore, tag, condivisione e commenti.
- Calcolare i minuti di lettura sul testo finale e mantenerli coerenti con la scheda nell’archivio.
- Creare un URL stabile e aggiungere la scheda in `articoli.html`. Guide, articoli e news appartengono a questo archivio; ogni nuovo articolo non richiede un pulsante nel menu.
- Collegare il contenuto da `risorse.html` quando è una risorsa gratuita, oppure dalla pagina pertinente.
- Aggiungere le immagini di contenuto all’Album senza duplicati; quelle editoriali non vanno automaticamente nella galleria fotografica della home.
- Aggiornare titolo SEO, descrizione, canonical, anteprima social, testi alternativi, dati strutturati dell’articolo e `sitemap.xml`.
- Collegare i commenti con uno slug univoco, verificare e pubblicare.

**Passaggio Supabase per ogni nuovo articolo:** registrare lo slug nella tabella `article_comment_pages`, facendolo coincidere con `data-article` del modulo. Nell’SQL Editor del progetto, sostituire lo slug nell’esempio:

```sql
insert into public.article_comment_pages (slug)
values ('slug-del-nuovo-articolo')
on conflict (slug) do nothing;
```

Se Codex non ha accesso amministrativo al progetto, prepara il comando e il proprietario lo esegue. La chiave pubblica del sito non consente di aggiungere record a questa tabella. Riutilizzare il database esistente: non ricrearlo per ogni articolo.

**Quando:** a ogni pubblicazione o variazione di testo, fonti e link. Conservare la data di pubblicazione originale e aggiornare la data di modifica quando pertinente.

## 2. Un nuovo laboratorio o evento

**Messaggio possibile:** «Aggiungi questo laboratorio ai Laboratori creativi e agli Eventi: titolo, descrizione, date, locandina e iscrizioni».

**Invia:** titolo, descrizione, date e orari, luogo o modalità online, fascia d’età, eventuale costo, posti/disponibilità se comunicati, scadenza e modalità di iscrizione, locandina e foto. Per più incontri serve la data dell’ultimo.

**Codex si occupa di:**

- Creare una sezione o scheda nella pagina pertinente, ad esempio `laboratori-creativi.html`. Per molti dettagli, creare una pagina dedicata e collegarla dai laboratori.
- Aggiungere sempre l’iniziativa in `eventi.html` e aggiornare `events-data.json` con URL, immagine, descrizione e data reale di conclusione. Il generatore rigenera l’archivio e le pagine dalle fonti editoriali, come documentato nella fase 2.
- Inserire locandina e foto nell’Album; aggiornare le gallerie dei laboratori dove pertinente.
- Curare SEO, anteprima social e sitemap. Usare dati strutturati `Event` per eventi con informazioni reali adatte a quello schema; non inventare date per servizi continuativi.
- Controllare iscrizioni, date e collegamenti prima della pubblicazione.

**Automatismo attuale:** all’apertura di Eventi, `assets/js/archive.js` sposta fra le esperienze concluse le schede con `data-end` precedente alla data corrente in Italia (`Europe/Rome`). L’ultimo giorno l’evento resta in corso; dal successivo viene mostrato come concluso. È una modifica della visualizzazione nel browser, non una riscrittura dei file GitHub. La pagina resta accessibile.

**Da aggiornare insieme alla chiusura:** testo della pagina, inviti a iscriversi, annunci nelle altre sezioni, eventuale resoconto e nuove foto. Annullamenti, rinvii, posti esauriti e nuove edizioni richiedono un intervento. L’automatismo riguarda soltanto la conclusione; uno stato «in arrivo» va gestito esplicitamente.

Conservare gli URL delle edizioni concluse. Le locandine passate devono essere riconoscibili come documentazione storica, non come nuove iscrizioni aperte.

**Quando:** all’annuncio, a ogni variazione, alla chiusura iscrizioni e dopo l’ultimo incontro.

## 3. Nuove foto e locandine

**Messaggio possibile:** «Aggiungi queste foto all’Album e ai laboratori; queste tre anche alla home».

**Invia:** originali, breve descrizione, attività/periodo e destinazione preferita. Usa foto adatte alla pubblicazione; evita documenti e dettagli personali che non devono apparire sul sito.

**Codex si occupa di:**

- Ottimizzare dimensioni e peso, creare miniature dove servono e mantenere la versione per l’ingrandimento.
- Confrontare le immagini esistenti anche se hanno nomi diversi, evitando duplicati nell’Album.
- Aggiornare `album.html`, categorie, didascalie, testi alternativi e numero di immagini nell’introduzione.
- Aggiornare le gallerie pertinenti: Studio, Laboratori e Locandine. L’articolo di giornale è attualmente insieme alle locandine.
- Inserire le foto adatte nella home se richiesto o pertinente. Le copie usate per lo scorrimento continuo non sono nuove foto da duplicare nell’archivio.
- Conservare popup sulla pagina corrente, X in alto a destra, chiusura da tastiera e ritorno alla foto selezionata.

L’Album raccoglie immagini di contenuto, non loghi o icone decorative. I loghi sponsor mantengono link esterni senza ingrandimento.

**Quando:** dopo nuove attività o all’arrivo di foto, locandine ed esempi di materiale.

## 4. Recensioni Google Maps e WhatsApp

**Messaggio possibile:** «Controlla le nuove recensioni Google, aggiungile senza duplicati e aggiorna media, numero e data di verifica».

**Invia:** profilo Google e, se disponibili, link alle singole recensioni. Per pubblicare testi integrali, fornisci i testi o un file come `recensioni.txt`. Per WhatsApp, testo e nome da mostrare. Se manca il tag, Codex lo chiede invece di assegnarlo arbitrariamente.

**Codex si occupa di:**

- Confrontare fonte, autore e testo. Una recensione modificata aggiorna la scheda esistente invece di crearne un’altra.
- Conservare la raccolta unica in `recensioni.html`, layout comune, tre colonne PC, tre schede iniziali e altre tre con «Mostra altro».
- Per Google, conservare le stelle effettive e il link originale, ricavando il titolo da una frase d’impatto della recensione. Non inventare citazioni o attribuire cinque stelle a chi ne ha assegnate meno.
- Per WhatsApp, mantenere stelle e dicitura «Recensione da WhatsApp» come concordato, senza conteggiarle fra le recensioni Google.
- Riportare il testo integrale fornito senza puntini di troncamento; conservare i tag approvati: Scuola, Università, Metodo e supporto.
- Aggiornare `google-reviews.json`, `reviews.json` quando necessario, `all-reviews.json`, schede HTML e conteggi dei filtri. I JSON non aggiornano da soli la pagina.
- Verificare media e numero complessivo sul profilo Google, aggiornare la data di consultazione e sincronizzare home e Recensioni. Nella home mantenere `/5`. Non calcolare la media Google mescolando WhatsApp o soltanto le recensioni selezionate per il sito.

**Quando:** indicativamente ogni mese o all’arrivo di più recensioni nuove. Non c’è sincronizzazione automatica con Google Maps.

## 5. Altre manutenzioni da fare insieme

Frequenze suggerite, non attività già pianificate.

| Cosa | Quando | Cosa aggiornare |
| --- | --- | --- |
| Pescara Solidale | A comunicazioni del Comune, prima delle scadenze e a ogni edizione | Avvisi ufficiali, ammissione, attivazione/utilizzo voucher, catalogo, servizi/tariffe, date, locandina, sponsor e link. Controllare anche richiami in Risorse gratuite, Lezioni Circolari, menu ed Eventi. |
| Lezioni Circolari | A variazioni; verifica a inizio anno scolastico | Disponibilità del fondo, partecipazione, richieste e condizioni effettive. Le domeniche gratuite sono state riattivate il 18 ottobre 2026 come iniziativa sociale autonoma; vedere la sezione dedicata sotto. |
| Servizi e materiale personalizzato | A variazioni; revisione a inizio anno scolastico | Offerta, materie, fasce d’età, modalità, condizioni, esempi di materiale e FAQ collegate. |
| Domande frequenti | A domande ricorrenti o risposte cambiate | Dubbi della segreteria, modalità, preventivi, accesso ai materiali e avvio dei percorsi. |
| Preventivi e iscrizioni | A cambio di modulo; prova ogni trimestre | Link lezioni e materiale distinti; apertura, destinazione delle risposte e condizioni di accesso. Il materiale richiede oggi un account Google. |
| Contatti, sede e social | Subito a ogni variazione | Telefono, WhatsApp, email, indirizzo/mappa e profili social in tutti i riquadri, footer e metadati pertinenti. |
| Numeri della home | A nuovi dati; verifica annuale | Studenti seguiti, esperienza e media Google. Le animazioni usano valori impostati: non raccolgono dati né aumentano automaticamente gli anni di esperienza. |
| Risorse gratuite | A nuove guide/materiali | Schede, articoli collegati e file scaricabili, evitando copie dello stesso articolo con URL differenti. |
| Collaborazioni e sponsor | A nuovi partner o variazioni | Nomi, loghi, link e contesto/edizione delle iniziative. |
| Privacy e cookie | A cambiamenti dei servizi; prima del passaggio definitivo al dominio | Informativa locale `privacy.html`: aggiornare fornitori, basi giuridiche, conservazione, cookie e collegamenti quando cambiano i trattamenti. Verificare anche gli avvisi nei commenti e nei moduli esterni. |
| Link e funzionamento | Ogni trimestre e dopo modifiche importanti | Pagine, immagini, moduli, Maps/Comune, popup, menu PC/telefono, filtri, animazioni e accessibilità. |
| Ricerca e indicizzazione | Dopo nuove pagine; verifica trimestrale | Sitemap, canonical, errori di scansione e Search Console se disponibile. SEO non garantisce tempi di indicizzazione o posizionamento. |
| Hosting e Supabase | A errori; verifica mensile | Esito dei deployment e disponibilità del progetto. Codex può diagnosticare con gli accessi disponibili; non monitora continuativamente. |

### Commenti: gestione in Supabase

I commenti arrivano nel database **senza ripubblicare il sito**. Apri Supabase → Table Editor → `article_comments`, verifica il contenuto e imposta `approved = true` per pubblicarlo. Puoi farlo direttamente o chiedere aiuto a Codex con accesso adeguato.

Controllo quotidiano o settimanale, secondo il volume. La coda ha un limite di 500 commenti in attesa; una coda mai gestita può sospendere nuovi invii. La pagina legge al massimo 100 commenti approvati per articolo: prima di superare tale soglia va aggiunta la paginazione.

La regola attuale è un nickname unico **su tutti gli articoli**, senza distinzione maiuscole/minuscole. Anche l’autore deve scegliere un altro nickname per un secondo commento. Cambiare questa regola richiede un intervento sul database.

Nel repository va soltanto la configurazione pubblica Supabase: mai password, chiavi segrete o `service_role`. Riutilizzare il progetto esistente per gli articoli futuri.

### Privacy: procedure adottate l’8 ottobre 2026

- Richieste/preventivi senza successivo rapporto: eliminare dopo 24 mesi dall’ultimo contatto, anche dalle copie operative pertinenti su email/Drive.
- Commenti in attesa o respinti: eliminare entro 90 giorni dall’invio. La policy non attiva una cancellazione automatica; al controllo Supabase non risulta installato `pg_cron`.
- Commenti approvati: fino alla pubblicazione dell’articolo, con riesame annuale e gestione delle richieste di rimozione.
- Foto/testimonianze: riesame annuale di pertinenza e autorizzazioni, rimozione in caso di revoca del consenso. Gestire anche le copie del repository sotto il controllo del centro: modificare la pagina non elimina la cronologia Git.
- Moderare prima di pubblicare, evitando dati sanitari, recapiti e dati personali di terzi; particolare attenzione ai minori. Non aggiungere una casella di consenso ai commenti senza rivalutare la base giuridica e la procedura.
- Collegare l’informativa anche nei Google Forms esterni; un link nel footer del sito non modifica i moduli Google. L’account personale Gmail non equivale a Google Workspace.
- La verifica del database conferma RLS e moderazione; accessi amministrativi/MFA, log, backup e accordi dei fornitori restano controlli organizzativi da completare. Il filtro RPC dei link `www.` e la protezione contro invii ripetuti richiedono un successivo intervento autorizzato sul database.
- Informativa di iscrizione e tempi di conservazione delle diagnosi richiedono una verifica separata; la pagina del sito non li convalida. Rivedere anche eventuali testimonianze pubblicate che rivelino DSA o altri dati sanitari.

## 6. Punti aperti al 8 ottobre 2026

La guida registra questi punti senza modificare i contenuti delle pagine.

- **Media verificata il 9 ottobre 2026:** Google Maps mostra `5,0`, 27 recensioni. Home e Recensioni sincronizzate; aggiornare insieme anche i JSON alle prossime verifiche.
- **Fine Pescara Solidale 2026:** conclusione registrata il 31 dicembre. Il passaggio automatico in Eventi non riscrive il voucher né rimuove menu e richiami nelle altre pagine. Serve un intervento di fine edizione.
- **Vecchio sito:** Collaborazioni (`/legal/`) rimanda ancora lì. Privacy e cookie policy è ora locale (`privacy.html`). Migrare Collaborazioni prima di dismettere l’hosting.
- **Dominio:** indirizzo pubblico e metadati usano GitHub Pages. Collegando `archimedecentrostudi.com`, aggiornare canonical, sitemap, anteprime social e dati strutturati; predisporre la continuità dei vecchi permalink.
- **Prove commenti:** tre invii tecnici del 7 ottobre, non pubblicati, hanno nickname che iniziano con «Verifica». Il proprietario può eliminarli dal progetto.

## 7. Regole per ogni pubblicazione

Codex legge questa guida prima di intervenire e la aggiorna quando cambia il funzionamento del sito.

1. Verificare il repository corrente, soprattutto in una nuova chat; non usare una vecchia copia locale come versione definitiva.
2. Conservare contenuti e stile non interessati. Classe A: grafiche elaborate di home e Tutti i servizi. Classe B: pagine secondarie con ingresso, ellisse e satelliti dove presenti. Rispettare movimento ridotto e uso da telefono.
3. Aggiornare pagina, archivi, dati di supporto e link pertinenti. Header e footer derivano dalle fonti comuni: modificare `site-data.json` o i componenti e rigenerare le pagine. Non aggiungere ogni articolo/evento al menu.
4. Verificare PC/telefono, link, immagini, popup, interazioni e metadati. Validare i dati strutturati usando informazioni reali.
5. Pubblicare nel ramo `main`, cartella principale; verificare GitHub Pages e risultato pubblico. Versionare gli script modificati quando necessario per evitare codice vecchio in cache.
6. Annotare in `CHANGELOG.md`; aggiornare guida e README se cambiano struttura/procedure. Riferire modifiche, verifiche e passaggi ancora necessari.

## Mappa dei file

| File | Ruolo |
| --- | --- |
| `index.html` | Home, numeri, mission, contatti, foto e storie |
| `percorsi.html`, `assets/js/percorsi.js`, `assets/css/servizi-grid.css` | Tutti i servizi: nove schede flip, griglia 3×3 PC, due colonne tablet, una su telefono |
| `laboratori-creativi.html`, `assets/js/album.js` | Laboratori e tre gallerie |
| `materiale-personalizzato.html` | Strumenti, esempi e preventivo materiale |
| `pescara-solidale.html`, `lezioni-circolari.html` | Programmi solidali |
| `risorse.html`, `domande-frequenti.html` | Risorse gratuite e FAQ |
| `recensioni.html`, `assets/js/reviews.js` | Schede, filtri e «Mostra altro» |
| `reviews.json`, `google-reviews.json`, `all-reviews.json` | Dati recensioni da tenere coerenti con l’HTML |
| `stili-di-apprendimento.html` | Primo articolo e modello di riferimento |
| `articoli.html`, `album.html`, `eventi.html`, `assets/js/archive.js` | Archivi, filtri e conclusione eventi |
| `events-data.json` | Registro eventi da aggiornare insieme all’HTML |
| `assets/js/article-comments.js`, `assets/js/comments-config.js` | Commenti e configurazione pubblica Supabase |
| `assets/css/styles.css`, `assets/css/archive.css` | Stile comune e impaginazione archivi |
| `assets/js/site.js`, `assets/js/home.js`, `assets/js/services-motion.js`, `assets/js/percorsi.js` | Menu, popup, anno footer, animazioni e schede servizi |
| `privacy.html`, `assets/css/privacy.css` | Informativa privacy e cookie, indice e impaginazione leggibile |
| `sitemap.xml`, `robots.txt` | Pagine e scansione |
| `README.md`, `GUIDA-GESTIONE.md`, `CHANGELOG.md`, `AGENTS.md` | Presentazione, gestione, cronologia e riferimento Codex |

Il solo caricamento di una foto o la sola modifica di un JSON non aggiorna tutte le pagine: elenchi, miniature e conteggi statici devono essere mantenuti insieme.


## Fonti condivise e generazione statica (9 ottobre 2026)

- `site-data.json` è la fonte unica per contatti, link dei due preventivi, social, indirizzi, menu/footer e riepilogo Google (media, massimo, quantità, data verificata e URL). I form lezioni e materiale sono distinti. Il numero WhatsApp deriva dal telefono principale. Gli indirizzi pubblico e legale mantengono le formulazioni approvate.
- `templates/header.html.in` e `templates/footer.html.in` sono i componenti condivisi. I file `*.html.in` delle pagine contengono il testo, il markup e le grafiche originali con segnaposto `{{...}}`. Modificare queste fonti; non correggere soltanto l’HTML generato.
- `python build_site.py` rigenera le 15 pagine e sincronizza esclusivamente i metadati Google di `google-reviews.json` e `all-reviews.json`. I testi e i tag delle singole recensioni restano nelle fonti attuali e devono essere aggiornati separatamente.
- Prima del commit eseguire `python -m unittest test_build_site.py` e `python build_site.py --check`. Il controllo rileva pagine non sincronizzate, segnaposto irrisolti, collegamenti/ancore locali mancanti e valori Google non validi. Non sostituisce la verifica visiva PC/telefono o la verifica esterna dei dati.
- `python build_site.py --output-dir _site` crea i file da pubblicare in una cartella nuova o vuota, escludendo modelli, script Python, configurazione centrale e documenti interni. GitHub Actions esegue test e controllo di sincronizzazione prima di creare e pubblicare questa versione statica.
- Aggiungendo una pagina, creare il relativo `nome.html.in` con `{{header}}` e `{{footer}}`, inserirla dove pertinente in navigazione/footer, rigenerare e aggiornare sitemap e archivi. Gli URL pubblici, il JavaScript, i CSS e le animazioni rimangono quelli esistenti.
- Articoli ed eventi sono ora generati dalle fonti editoriali: vedere la fase 2 sotto. Nessun servizio esterno o cookie nuovo.

## Modelli editoriali e archivi automatici — fase 2 (9 ottobre 2026)

I contenuti restano statici e approvati da Archimede Regia. Articoli ed eventi ora vengono generati da fonti separate dall’impaginazione, senza nuovi servizi esterni.

### Pubblicare o aggiornare un articolo

1. Inserire il record in `articles-data.json`. L’articolo esistente documenta tutti i campi: slug/URL stabile, titolo visibile diviso in `titleFirst`/`titleEmphasis`, titolo SEO, descrizione e sintesi, sezione/capitolo, date ISO con fuso, autore, tag e immagine (file, alt, larghezza/altezza).
2. Scrivere il corpo in `slug.content.html`: paragrafi, elenchi, citazioni, fonti e immagini editoriali, senza header/footer, metadati, sidebar o modulo commenti. I file HTML di contenuto sono fonti revisionate, non importazioni automatiche da paper o pagine web. Il modello può usare segnaposto immagine `{{article.imageUrl}}`, `{{article.imageAlt}}`, `{{article.imageWidth}}` e `{{article.imageHeight}}`.
3. `templates/article.html.in` è il layout comune; `templates/article-comments.html.in` il modulo condiviso; `templates/article-card.html.in` e `templates/resource-card.html.in` generano le anteprime. Il vecchio `templates/stili-di-apprendimento.html.in` è soltanto un segnaposto di compatibilità: modificare i dati e il corpo, non quel file. Un nuovo articolo non necessita di un nuovo modello di pagina.
4. La generazione aggiorna pagina, scheda Articoli, filtri e link dei tag (anche tag con spazi), minuti di lettura, canonical/anteprima social, dati `BlogPosting` e sitemap. `featuredInResources: true` aggiunge anche la scheda a Risorse gratuite; `resourceSummary` consente una sintesi dedicata. Il calcolo usa 200 parole/minuto, arrotondato per eccesso, minimo un minuto; esclude menu, commenti e sidebar.
5. `comments: true` mantiene il servizio Supabase e usa lo slug del record. Per nuovi slug resta necessario l’inserimento in `article_comment_pages` descritto nella sezione commenti: il generatore non scrive nel database. `comments: false` omette il modulo e i suoi script. Non cambiare lo slug di un articolo già commentato senza migrare i relativi collegamenti.

L’agente Autore consegna testo, proposta di titolo/sintesi, immagini/alt, tag, autore e fonti. Regia revisiona e converte questi contenuti nelle fonti sopra; l’utente può continuare a inviare bozze senza scrivere JSON o HTML. Le foto nuove richiedono ancora ottimizzazione e aggiornamento dell’Album: la generazione editoriale non deduplica automaticamente le immagini.

### Pubblicare o aggiornare un evento

1. Inserire il record in `events-data.json`: slug, URL, titolo, conclusione `end` in formato `YYYY-MM-DD`, locandina `image`, sintesi `desc` e file del corpo `contentFile`. Per una pagina nuova usare `layout: "standard"`: `templates/event-page.html.in` genera titolo, locandina, testo, eventuale link iscrizioni, metadati e navigazione. Si possono fornire `titleFirst`, `titleEmphasis`, `eyebrow`, `intro`, `description` e `tags`.
2. `status` può essere `current`, `upcoming`, `past` o `cancelled`. I record conclusi/annullati sono inseriti nell’archivio storico; le iscrizioni della pagina standard non vengono mostrate per questi stati. Nel browser resta il passaggio automatico alle esperienze concluse dopo `end`, con data italiana. Questo non chiude autonomamente iscrizioni esterne né riscrive i testi delle pagine.
3. `featuredInLabs: true` genera una scheda nella pagina Laboratori creativi per iniziative non concluse/annullate. Impostando `status: "past"` il richiamo viene tolto dai laboratori, ma pagina e scheda storica restano accessibili. Alla chiusura controllare comunque testi, locandine e iscrizioni esterne.
4. Per pagine specifiche, come Pescara Solidale, `layout: "existing"` conserva il modello dedicato `templates/pescara-solidale.html.in`; i testi delle sezioni sono in `content/pescara-solidale-2026.content.html`. Titolo SEO, sintesi archivio, immagine, data finale e dati della presentazione provengono dal record. Le altre scadenze e istruzioni del voucher restano contenuto da verificare con le fonti ufficiali.
5. `Event` viene generato solo quando sono fornite data iniziale `startDate` e `location` reali; `endDate` è opzionale, altrimenti viene usata `end`. Un programma noto soltanto per la data finale conserva dati `WebPage`. Non inventare date, luogo, prezzi o disponibilità per completare lo schema. Eventi annullati dichiarano `EventCancelled`. Riferimenti: https://schema.org/Event e https://schema.org/BlogPosting.

### Generazione e pubblicazione

- Eseguire `python build_site.py`, poi `python -m unittest test_build_site.py` e `python build_site.py --check`. Il workflow esistente esegue anche i nuovi test editoriali tramite la suite principale.
- La sitemap viene generata dalle pagine effettive; per gli articoli usa la data di modifica dichiarata. `publishing.baseUrl` in `site-data.json` centralizza il prefisso degli URL SEO/condivisione, mantenendo il valore già approvato.
- Nessuna scheda vuota viene pubblicata come esempio. I test dei nuovi articoli/eventi usano contenuti di prova soltanto in memoria.
- Fonti JSON editoriali, corpi `.content.html`, modelli e script Python non entrano nell’artefatto pubblico `_site`; il visitatore riceve le pagine complete.
- Questa fase completa i modelli articolo/evento. Gallerie fotografiche e testi delle recensioni mantengono le procedure di aggiornamento documentate.

## Associazione e 5×1000 (9 ottobre 2026)

Denominazione e CF provengono da `organization` in `site-data.json`; sede legale confermata dall’utente al numero 21. Il footer mostra i dati associativi e due colonne di navigazione.

La pagina `templates/cinque-per-mille.html.in` usa il CF condiviso, mostra l’anno finanziario effettivamente verificato e collega le fonti ufficiali. Accreditamento AF 2026 verificato il 9 ottobre nell’elenco aggiornato dell’8 maggio 2026 del Ministero; CF 91178750682, ETS/APS ARCHIMEDE CENTRO STUDI, sezione APS. Il numero di repertorio 154455 compare nella fonte ma non è aggiunto al footer su richiesta dell’utente.

Prima di una nuova campagna verificare l’accreditamento e aggiornare anno/fonti/data, istruzioni e scadenze della dichiarazione. Non presentare l’iscrizione RUNTS come prova sufficiente dell’accreditamento al 5×1000. Controllare separatamente gli eventuali obblighi di rendicontazione/pubblicazione per somme effettivamente ricevute. Non pubblicare IBAN, nomi dei donatori o dati della dichiarazione senza una richiesta specifica. Nessun pagamento o raccolta di dati avviene nella pagina; il pulsante copia soltanto il CF negli appunti su azione dell’utente.

## Recensioni Facebook e media unica della home — 9 ottobre 2026

- Raccolta unica: 50 schede (27 Google, 8 WhatsApp, 15 Facebook aggiuntive). Beatrice Acitelli e Selene Giallo/Selen Giallorenzo hanno una sola scheda con entrambe le fonti. Robert Frasheri resta escluso per scelta del centro.
- Facebook: 18 recensioni e 100% positive sulla piattaforma. Questi totali includono duplicati/esclusioni e non sono il conteggio delle nuove schede del sito. Dati in site-data.json e facebook-reviews.json; testi e fonti delle schede in all-reviews.json e recensioni.html.in.
- La home usa una media unica calcolata automaticamente da build_site.py sulle schede uniche Google e Facebook in all-reviews.json. Convenzione esplicitamente approvata: una raccomandazione positiva Facebook vale 5/5. Le stelle decorative WhatsApp non sono voti e non entrano nel calcolo. La pagina Recensioni conserva la media originale Google e il riepilogo Facebook; non alterare google.rating per farlo coincidere con la home.
- Le schede Facebook indicano Consiglia senza attribuire stelle native alla piattaforma. Testi coincidenti: aggiungere additionalSources alla scheda esistente, senza un secondo record valutato. Testi differenti dello stesso autore possono restare separati. Preservare gli ID e i tag approvati.
- Per aggiornamenti futuri: verificare accesso e testi completi, evitare commenti/copie di scorrimento, rimuovere parametri di tracking dai link, aggiornare i filtri e la data. Una raccomandazione negativa richiede una convenzione esplicita prima del nuovo calcolo.

## Preferenze editoriali — 9 ottobre 2026

Nessuna firma visibile; mantenere autore organizzazione nei metadati SEO. Usare immagini pertinenti, poche emoji, fonti finali con 🏷️ e il blockquote celeste del template. Per immagini esterne verificare fonte e diritti. Per immagini generate conservare il prompt editoriale.

## Badge per lasciare recensioni

I badge personalizzati sotto i riepiloghi Google e Facebook sono link statici, senza SDK o widget esterni. Usano gli URL centralizzati `google.url` e `facebook.url` in `site-data.json`: aprono le pagine recensioni, dove il visitatore può scrivere il proprio contributo (la piattaforma può richiedere accesso). Stile comune in `assets/css/review-platforms.css`. Trustpilot usa il Review Collector ufficiale fornito dal centro, come descritto sotto.

## Home fotografica — 9 ottobre 2026

La prima schermata mostra solo eyebrow e titolo originali sopra la foto dell’aula verde, con opacità 75% su PC e telefono e ombra nera intensa sul titolo, sottotitolo e freccia. La freccia porta a `#metodo`, dove sono collocati prima i quattro dati di Archimede, poi mission e conversazione. Tre azioni affiancate nella conversazione: WhatsApp, email e percorsi (`percorsi.html`, Tutti i servizi). Il quaderno rimosso dalla home è conservato in `assets/images/quaderno-home.svg`; CSS/JS condivisi delle animazioni restano per le altre grafiche. `assets/css/home-layout.css` contiene le nuove regole dedicate: gli altri sfondi conservano opacità 20% PC / 15% telefono.

## Trustpilot Review Collector — 9 ottobre 2026

Solo Recensioni carica il bootstrap TrustBox ufficiale HTTPS, asincrono, e il widget fornito dall’utente (template 56278e9abfbbba0bdcd568bc, businessunit 6ac9236aca514bb722fefa34). Il data-token è parte del codice pubblico del widget, non una chiave amministrativa. Tre riquadri su PC, impilati fino a 950px. Il Collector non mostra punteggio o conteggio: non inventarli né aggiungerli alla media della home. Il link nel widget è il fallback senza script. Per aggiungere un riepilogo Trustpilot usare un codice/valori verificati successivamente. Privacy aggiornata per richieste al fornitore e misurazioni del widget; FAQ ufficiali consultate dichiarano assenza di cookie e tecnologie analoghe nel TrustBox. Ricontrollare al cambio di widget.

Titolo hero aggiornato: sans serif peso 900, fino a 104px su PC, prima riga bianca e seconda arancione in corsivo grassetto; ombra nera 4px 4px 6px ispirata al riferimento CEPU. Regole limitate alla home.

## 10 ottobre 2026 — Loghi
Rimosso dalla pagina Pescara Solidale il logo del Comune su richiesta del centro; i riferimenti informativi al programma rimangono. Nella pagina 5×1000 inserito logo grafico originale Archimede in SVG, non un marchio istituzionale. Stile dedicato in support-logos.css. Non reintrodurre lo stemma senza conferma del centro.

## 11 ottobre 2026 — Nuove recensioni
Google: 28 recensioni, media visualizzata 5,0. Trustpilot: 4 recensioni a 5 stelle, TrustScore 4,0 distinto dalla media aritmetica. Testi integrali forniti dal centro. Davide, Alice, Valentina e Stefano: Scuola. Selen: Università, identità confermata uguale a Selen Giallorenzo/Selene Giallo: una scheda, testi differenti conservati con attribuzione e tre fonti. Raccolta: 54 schede, 46 valutazioni uniche nella media home (WhatsApp escluso). I voti Trustpilot entrano nel calcolo, il TrustScore no. Archivio originale in trustpilot-reviews.json; eventuali fonti aggiuntive non aggiungono voti.

## Organizzazione del repository — 11 ottobre 2026
Modelli in `templates/`, corpi editoriali in `content/`, immagini in `assets/images/`, CSS in `assets/css/`, JavaScript in `assets/js/`, note sulle immagini in `docs/`. Le menzioni storiche di nomi senza cartella vanno risolte in queste directory. I JSON, gli script Python, i test e gli HTML generati restano in radice. `layout.py` mantiene gli URL pubblici dei file invariati copiando gli asset nella radice del sito generato. Non inserire i prefissi delle cartelle sorgente negli URL HTML/CSS/JS: ad esempio `assets/images/logo.png` resta pubblicato come `./logo.png`. Per anteprime compilare con `python build_site.py --output-dir _site` e servire `_site`, non la radice del repository. I comandi di build e test restano invariati. `archivio/` non viene pubblicato.

## 13 ottobre 2026 — Statistiche GoatCounter
Dashboard privata https://archimede-mv.goatcounter.com/. analytics.js nel footer condiviso carica il contatore solo sul dominio di produzione. Sessioni, visite individuali, localizzazione, schermo e lingua disattivati; referrer limitato al dominio, path senza query/hash. Conta visualizzazioni, non utenti unici. Non cambiare impostazioni senza riallineare privacy. Nessuna chiave API necessaria.


## 14 ottobre 2026 — Nuova palette del brand
Applicata la palette approvata: blu zaffiro #103B66, rosso rubino #C93B2B, bianco #FFFFFF, grigio #F4F6F9, carbone #1A1D20 e blu notte #0B2540. Aggiornati CSS condivisi, grafica SVG incorporata e sorgente, logo planetario vettoriale, favicon e metadati. Pulsanti rossi con testo bianco; footer blu notte. Le fotografie e i marchi di terzi mantengono i colori originali. Font, impaginazione, contenuti e animazioni rimangono quelli approvati. Il vecchio logo è conservato nell’archivio non pubblicato. Riferimento corrente: STILE-E-COMPONENTI.md.


## 15 ottobre 2026 — Sezioni, banner e capitoli della guida
Tutti i servizi: ripristinati i colori naturali della foto introduttiva, senza velo blu, con titoli blu/rosso; elenco servizi rosso rubino, testo bianco e retro delle schede blu. Imparare facendo nei Laboratori su rosso; WhatsApp accanto alla mission rosso con testo bianco. Banner contatti con etichetta colorata, testi chiari, pulsante principale rosso o blu e alternativa su grigio. Introduzione Risorse su grigio #F4F6F9; Album su rosso e Eventi su blu pieno, testi e accenti adattati.
I due capitoli della guida in Risorse gratuite sono in un unico componente .guide-gallery: mantenere integralmente le resource-card generate e i rispettivi link. Frecce precedente/successivo, contatore, scorrimento touch, focus/tastiera e prefers-reduced-motion gestiti da assets/js/guide-gallery.js; senza JavaScript i capitoli restano raggiungibili con scorrimento orizzontale. Non duplicare gli articoli o inventare nuove guide per separare i capitoli.


## 16 ottobre 2026 — Nuove recensioni e verifica piattaforme
Inserite Amel Touit e Christie Aybar da Google Maps (entrambe Scuola), Veronica Ghinfanti (Università) e Khady Sonko (Scuola) da Trustpilot. Tag confermati dall’utente. Testi completi e link individuali letti direttamente dalle pagine originali. Google: 5,0/5, 30 recensioni; Trustpilot: TrustScore 4,3/5, 9 recensioni, tutte a 5 stelle. Facebook verificato: 100% positivo, 18 recensioni; aggiornata la data del riepilogo, senza alterare le precedenti date di lettura delle singole schede. Tutte le verifiche del riepilogo sono del 16 ottobre 2026.
Raccolta unica: 61 schede, filtri Scuola 25 / Università 14 / Metodo e supporto 22. Media home ricalcolata automaticamente sulle valutazioni effettive delle tre piattaforme, esclusi WhatsApp e duplicati; TrustScore distinto dalla media dei voti. Nessuna modifica a grafica o impaginazione.


## Guida di orientamento universitario nell’era dell’AI — 17 ottobre 2026

Serie distinta dalla Guida all’apprendimento; sezione nei dati: `Orientamento universitario nell’era dell’AI`. Primo capitolo: `scegliere-universita-era-ai.html`, fonti ILO 2025, OECD 2026, AlmaLaurea 2026 e Universitaly, con riferimenti finali. Immagini editoriali originali conservate nel pacchetto di lavoro; WebP pubblici e Album aggiornati. Slug registrato in `article_comment_pages` in Supabase il 17 ottobre con SELECT di conferma; moderazione e nickname restano quelli condivisi.

Le risorse raggruppano automaticamente gli articoli con `featuredInResources` per `section`, con gallerie e ID indipendenti. Mantenere identica la `section` nei capitoli della stessa guida, numerare `chapter` e aggiungere facoltativamente `resourceCover` per il testo della copertina. Una nuova serie non deve finire nella galleria di un’altra. Con un solo capitolo i comandi sono nascosti; da due capitoli il componente li attiva.

Piano editoriale di riferimento, cadenza settimanale proposta (non pubblicazioni automatiche):

| Capitolo | Tema | Data obiettivo |
| --- | --- | --- |
| 1 | Scegliere l’università nell’era dell’AI: da dove cominciare | 17 ottobre 2026 |
| 2 | Dai tuoi interessi alle attività che vuoi imparare | 24 ottobre 2026 |
| 3 | Leggere un piano di studi oltre il titolo | 31 ottobre 2026 |
| 4 | AI e lavoro: interpretare dati e scenari | 7 novembre 2026 |
| 5 | Costi, accesso e vita universitaria | 14 novembre 2026 |
| 6 | Dalle informazioni a un piano di scelta | 21 novembre 2026 |

Ricerca verifica fonti e annualità per ogni capitolo, Autore prepara testo e metadati, Fotografo le immagini, Conformità e Qualità le verifiche pertinenti; Regia pubblica. Social Media prepara il lancio del 18 ottobre; i materiali non equivalgono a post già programmati. Nessuna graduatoria di lauree immuni dall’AI o garanzia di occupazione. Distinguere esposizione dei compiti, adozione e sostituzione effettiva; non attribuire dati globali a studenti italiani.


## 18 ottobre 2026 — Domeniche gratuite e banner iniziative

Pagina `domenica-si-studia-gratis.html`: iniziativa sociale ripetibile, gratuita, in presenza e per le materie scolastiche (non universitarie), con prenotazione WhatsApp al numero principale. Orari e durata da concordare; nessuna fine fissata, prevista almeno fino a Natale 2026. Non presentarla come lezione di prova né archiviare automaticamente a Natale. Locandina recuperata dal post ufficiale e inserita nell’Album. FAQ collegata; nessun richiamo in Tutti i servizi.

Gli eventi possono ora omettere `end` quando non hanno una conclusione definita. `periodLabel` descrive la ricorrenza senza inventare una data; pagina e scheda omettono `time` e `data-end` vuoti. `archive.js` sposta automaticamente solo gli eventi con una data finale reale. Per chiudere l’iniziativa usare `status: "past"` (o `cancelled`), aggiornando testo e prenotazioni; non serve introdurre una data fittizia. Gli eventi con data mantengono comportamento e scadenze precedenti. Lo schema resta WebPage senza una data iniziale e un luogo adatti a Event.

`featuredInHome: true` genera un banner dopo i numeri della home per iniziative attive: due colonne PC, una su telefono, nessuno scorrimento automatico. I due attuali sono Pescara Solidale (blu) e domeniche (rosso). Campi facoltativi: `homeTheme` blue/ruby, `homeEyebrow`, `homeTitle`, `homeSummary`, `homeCta`. Stati past/cancelled rimuovono il banner alla rigenerazione. Alla scadenza di Pescara Solidale aggiornare lo stato e rigenerare anche i banner; il solo spostamento nel browser dell’archivio non modifica la home. Per il futuro laboratorio di corsivo riutilizzare il componente dopo conferma dei dettagli, senza schede vuote. `registrationLabel` personalizza il pulsante della pagina evento.


## 18 ottobre 2026 — Laboratorio di corsivo
Pagina `laboratorio-corsivo.html`, titolo «Riscopriamo il corsivo!», locandina originale recuperata dal post Facebook del 6 ottobre (foto1750855940380889) e riscontro del post Instagram DeKDsjKGE56 nella griglia pubblica. Il testo completo è stato letto su Facebook. Bambini e ragazzi, piccoli gruppi, collegamenti delle lettere, leggibilità e fluidità, iscrizioni aperte. Calendario, modalità, durata e quota non pubblicati nei social: rimandare alla segreteria senza dichiarare gratuità, date o modalità non confermate. Nessuna promessa clinica o rieducativa.
Scheda Eventi senza `end`; richiamo nei Laboratori con `featuredInLabs`, terzo banner home con `featuredInHome` e `homeTheme: "midnight"`; locandina nell’Album. La griglia banner si adatta al numero di iniziative, con tre colonne su PC e una su telefono, senza scorrimento automatico. Archiviare e rimuovere i richiami tramite stato esplicito e rigenerazione quando finirà l’iniziativa. Nessuna modifica ai social.


## 18 ottobre 2026 — Banner fotografico a scorrimento
La richiesta successiva dell’utente sostituisce la griglia di banner colorati: ora la home mostra un solo banner orizzontale fotografico con le iniziative a scorrimento. Le foto del centro già presenti nel sito sono indicate dal campo `homeImage` in events-data.json; il vecchio `homeTheme` non serve più. Il generatore verifica l’esistenza della foto; ogni pulsante apre `event.url`, mai il link di iscrizione o WhatsApp. Le pagine evento mantengono i propri contatti e pulsanti.
Scorrimento automatico ogni 4 secondi solo quando il banner è visibile e la scheda attiva. Pausa su hover/focus e controllo Pausa/Riprendi; frecce circolari, tasti sinistra/destra sul contenitore e scorrimento touch. Le azioni manuali interrompono l’autoplay; con movimento ridotto niente autoplay né scorrimento animato. Slide non correnti inerti e nascoste alle tecnologie assistive solo dopo avvio JavaScript; senza JavaScript restano raggiungibili con scorrimento nativo. CSS/JS dedicati initiative-carousel, caricati solo nella home.


## 18 ottobre 2026 — Domeniche in Risorse gratuite
Il campo evento `featuredInResources` genera una sezione con descrizione, locandina e collegamento alla pagina dell’iniziativa in Risorse gratuite. Sono mostrati soltanto eventi attivi; alla conclusione aggiornare lo stato e rigenerare il sito. Le domeniche sono gratuite, in presenza, per materie scolastiche; prenotazioni e dettagli restano nella pagina evento. Banner home accelerato da 7 a 4 secondi su richiesta.


## 18 ottobre 2026 — Dispensa esterna di Analisi 1
In Risorse gratuite, tra le guide, la sezione `guida-analisi-1` rimanda a https://chasemaneuver.github.io/Analisi-1/ con attribuzione a Michelle Vrapi. Link esterno in nuova scheda, indicazione accessibile e rel=noopener. Scheda nel modello Risorse; nessun articolo duplicato negli archivi e nessuna copia dei capitoli. Prima di cambiare descrizione o URL verificare il sito di destinazione.

## 21 ottobre 2026 — Lavora con noi
Pagina lavora-con-noi.html, nel menu Il centro e nel footer dopo le FAQ. Stato confermato il 21 ottobre 2026: nessuna posizione aperta, candidature spontanee sempre ricevibili via email alla segreteria. Ambiti: docenza/tutoraggio, educazione/supporto allo studio, laboratori, segreteria. Modalità in presenza/online; competenze e titoli valutati per l’eventuale attività senza requisiti inventati. Il link mailto non invia automaticamente messaggi e non può allegare il CV: il candidato lo aggiunge nella propria app. Nessun JobPosting, nessun form o nuovo database. Informativa privacy #candidature-privacy e conservazione massima di 12 mesi dalla ricezione, approvata dall’utente; eliminazione periodica a cura del centro e link all’informativa al primo contatto utile. Prima di pubblicare vere offerte occorre aggiornarle con condizioni e requisiti verificati. Non modificare il numero WhatsApp per le candidature.

Il numero di righe delle due colonne del footer è calcolato da build_site.py (`footerRows`) in base ai link, per evitare una terza colonna quando si aggiungono voci.

## 21 ottobre 2026 — Titolo e categorie nel footer
Il footer usa footerGroups, generato dalle categorie di navigation con i testi dei link definiti in footer. Mantiene due colonne: Il centro/Percorsi e Risorse/Archivio. Non duplicare i link in HTML; aggiornare le fonti centralizzate e rigenerare tutte le pagine. Il vecchio footerRows non è più utilizzato.

## 21 ottobre 2026 — Griglia delle guide gratuite
Risorse gratuite: introduzione con titolo/eyebrow a sinistra e testo/link archivio a destra. Sotto, resources-guide-grid mostra due guide per riga PC e una sotto850px. Ogni serie mantiene la sua galleria di capitoli e i propri controlli. La dispensa esterna Analisi1 è la terza guida, senza duplicazioni. CSS dedicato resources-layout.css caricato soltanto in Risorse.

## 21 ottobre 2026 — Banner iniziative a 2 secondi
Intervallo del carosello iniziative della home impostato a2000ms su richiesta. Pausa su hover/focus, controlli manuali, arresto fuori vista e movimento ridotto restano invariati.

## 30 ottobre 2026 — Capitolo 2 orientamento universitario
Slug: interessi-attivita-scelta-universitaria. Stessa section della guida universitaria, chapter2 e tag Orientamento/Università/Intelligenza artificiale. Diario senza punteggi e personaggi immaginari; copertina editoriale nella categoria Articoli dell’Album, senza inserirla nelle foto documentarie. Il capitolo1 collega il nuovo approfondimento. Per capitoli successivi mantenere raggruppamento e regole comuni.

## 3 novembre 2026 — Manutenzione tecnica

Le gallerie usano le anteprime -thumb.webp; i link di ingrandimento conservano gli originali. Procedura riproducibile in tools/optimize_previews.py, con Pillow richiesto solo per la manutenzione delle immagini. Normale build senza dipendenze aggiuntive. Conservare dimensioni width/height e lazy loading. Prima di nuove modifiche consultare docs/MANUTENZIONE-CODICE-2026-11-03.md e rieseguire test e build check.

## 5 novembre 2026 — Testimonianze senza piattaforma

Stefano Cicalini e Davide Di iorio sono conservati come kind:manual, senza link o marchio Trustpilot, con testi e tag Scuola originali. Gli ID storici sono mantenuti per i collegamenti alle schede. Non rimuoverli automaticamente confrontando l’elenco Trustpilot. Non conteggiarli nel riepilogo Trustpilot o nella media complessiva delle piattaforme.

La pagina Tutti i servizi si apre con quattro pulsanti centrati. La scelta mostra le schede in pagina. I collegamenti diretti alle schede restano disponibili e senza JavaScript il catalogo è visibile.

Il banner Eventi usa le immagini della proprietà image in events-data.json. I filtri agiscono sulle iniziative attive; le esperienze concluse restano nella griglia. Il cambio avviene ogni sette secondi.
