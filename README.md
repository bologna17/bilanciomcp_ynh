# Tool Bilancio MCP per YunoHost

Pacchetto YunoHost del [server MCP per AGESCI Tool Bilancio](https://github.com/bologna17/agesci_tool_bilancio_mcp_server).

Permette a un assistente IA (per esempio Claude o Le Chat) di consultare il bilancio e di gestire voci, categorie, conti e giroconti su AGESCI Tool Bilancio, anche importando estratti conto. Ogni utente accede con le proprie credenziali, che non vengono salvate.

## Installazione

1. Aggiungi in YunoHost un dominio o sottodominio dedicato, con il certificato Let's Encrypt.
2. Da Applicazioni → Installa, in fondo alla pagina, incolla l'indirizzo di questo repository.
3. Scegli il dominio e indica chi gestisce il servizio.

Da riga di comando:

```bash
sudo yunohost app install https://github.com/bologna17/bilanciomcp_ynh
```

## Aggiornamenti dalla webadmin

Questo repository contiene anche un piccolo catalogo di app per YunoHost (cartella `catalogo/`).
Aggiungendolo una volta sola, la webadmin mostra quando c'è una versione nuova e la installa con
il pulsante "Aggiorna" (Applicazioni → Tool Bilancio MCP), senza riga di comando.

Configurazione, da fare una volta sul server. Controlla prima se il file esiste già:

```bash
cat /etc/yunohost/apps_catalog.yml
```

Se non esiste (caso normale), crealo con il catalogo ufficiale e questo:

```bash
sudo tee /etc/yunohost/apps_catalog.yml > /dev/null <<'FINE'
- id: default
  url: https://app.yunohost.org/default
- id: bilanciomcp
  url: https://raw.githubusercontent.com/bologna17/bilanciomcp_ynh/main/catalogo
FINE
sudo yunohost tools update apps
```

Se esiste già, aggiungi in fondo solo le ultime due righe dell'elenco, senza togliere le altre.
Il catalogo ufficiale (`default`) deve restare, altrimenti spariscono le altre app installabili.

YunoHost controlla i cataloghi ogni giorno; per controllare subito, Strumenti → Aggiornamenti
nella webadmin oppure `sudo yunohost tools update apps`.

Da riga di comando l'aggiornamento è:

```bash
sudo yunohost app upgrade bilanciomcp
```

Senza catalogo serve l'indirizzo del repository:

```bash
sudo yunohost app upgrade bilanciomcp -u https://github.com/bologna17/bilanciomcp_ynh
```

Prima di ogni aggiornamento YunoHost fa un backup e, se l'aggiornamento fallisce, ripristina la versione precedente.

## Cosa installa

- un ambiente Python con le versioni esatte delle dipendenze indicate dal server (`requirements.txt`);
- un servizio systemd isolato, che può scrivere solo nella propria cartella dati;
- la configurazione nginx per il dominio, con le risposte in streaming non bufferizzate.

Il backup comprende l'elenco dei client OAuth registrati, che non contiene credenziali né token.

## Pubblicare una nuova versione (per chi mantiene il pacchetto)

1. Aggiorna `manifest.toml` (versione, url e sha256 delle sorgenti) e fai il commit.
2. Rigenera il catalogo, che punterà a quel commit, e fai il commit anche di questo:

   ```bash
   python3 catalogo/aggiorna.py
   git add catalogo && git commit -m "catalogo: versione X"
   ```

3. Dopo il push, entro un giorno i server con il catalogo configurato mostrano l'aggiornamento.

YunoHost propone l'aggiornamento solo se la versione nel catalogo è più alta di quella
installata (per esempio `0.2.0~ynh2` → `0.2.0~ynh3` o `0.3.0~ynh1`).
