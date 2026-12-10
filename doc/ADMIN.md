## Configurazione

Nome del gestore e contatto mostrati nella pagina di accesso si cambiano da Applicazioni → Tool Bilancio MCP → Impostazioni.

## Aggiornamenti

Se il catalogo di questa app è configurato (vedi il README del pacchetto), le nuove versioni compaiono qui con il pulsante "Aggiorna". Altrimenti l'aggiornamento si fa da riga di comando con `sudo yunohost app upgrade __APP__ -u https://github.com/bologna17/bilanciomcp_ynh`. In entrambi i casi YunoHost fa prima un backup e torna alla versione precedente se qualcosa va storto. Dopo l'aggiornamento gli utenti devono rifare l'accesso dall'assistente.

## Riavvii

Le sessioni sono tenute solo in memoria: dopo un riavvio, un aggiornamento o un ripristino gli utenti devono rifare l'accesso dall'assistente.

## Log

Il registro del servizio è in `/var/log/__APP__/__APP__.log`, visibile anche da Servizi → __APP__. Contiene i codici socio di chi accede e gli id delle voci inserite, modificate ed eliminate (con il codice socio di chi ha fatto l'operazione), mai password o token. Il registro è incluso nei backup.

## Sicurezza

Cosa resta sul disco (e nei backup): l'elenco degli assistenti registrati (per esempio Claude), la configurazione e il registro. Password e token non vengono mai scritti su disco: la password serve solo al momento dell'accesso, i token stanno nella memoria del servizio finché è attivo. Anche in caso di crash la memoria non viene salvata su disco.

Per ogni utente collegato il servizio tiene in memoria il token di Tool Bilancio, che vale 7 giorni dall'accesso e permette di operare sul bilancio con i permessi di quell'utente. Tool Bilancio non offre un modo per revocarlo prima della scadenza: nemmeno il pulsante "Logout" dell'app web lo invalida.

Gli altri utenti e le altre app del server non possono leggere la memoria del servizio. Chi invece ottiene l'accesso come root, mentre il servizio è attivo, può leggere i token degli utenti collegati e intercettare gli accessi successivi. Per questo conviene:

- tenere YunoHost e il sistema aggiornati;
- accedere via SSH solo con chiave, senza password e senza login diretto come root;
- installare sul server solo le app che servono davvero.

## In caso di sospetta intrusione

1. Riavvia il servizio (Servizi → __APP__ → Riavvia, oppure `sudo systemctl restart __APP__`): tutte le sessioni si chiudono e gli assistenti non possono più operare finché gli utenti non rifanno l'accesso. Se serve, fermalo del tutto finché la situazione non è chiarita.
2. Ricorda che il riavvio non revoca su Tool Bilancio i token eventualmente già copiati: restano validi fino a 7 giorni dall'ultimo accesso di ciascun utente.
3. Dal registro ricava chi si è collegato negli ultimi 7 giorni (righe "Login riuscito per socio ...") e avvisa quelle persone, chiedendo di controllare su Tool Bilancio le voci dei loro incarichi.
4. Controlla nel registro le operazioni di scrittura (righe "Inserita voce", "Modificata voce", "Eliminata voce") per individuare quelle non riconosciute.
5. Segnala l'accaduto ai gestori di Tool Bilancio: sono gli unici che possono invalidare i token prima della scadenza.
