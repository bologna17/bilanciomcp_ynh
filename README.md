# Tool Bilancio MCP per YunoHost

Pacchetto YunoHost del [server MCP per AGESCI Tool Bilancio](https://github.com/bologna17/agesci_tool_bilancio_mcp_server).

Permette a un assistente IA (per esempio Claude o Le Chat) di consultare il bilancio e inserire, modificare ed eliminare voci su AGESCI Tool Bilancio. Ogni utente accede con le proprie credenziali, che non vengono salvate.

## Installazione

1. Aggiungi in YunoHost un dominio o sottodominio dedicato, con il certificato Let's Encrypt.
2. Da Applicazioni → Installa, in fondo alla pagina, incolla l'indirizzo di questo repository.
3. Scegli il dominio e indica chi gestisce il servizio.

Da riga di comando:

```bash
sudo yunohost app install https://github.com/bologna17/bilanciomcp_ynh
```

## Aggiornamento

```bash
sudo yunohost app upgrade bilanciomcp -u https://github.com/bologna17/bilanciomcp_ynh
```

Prima di ogni aggiornamento YunoHost fa un backup e, se l'aggiornamento fallisce, ripristina la versione precedente.

## Cosa installa

- un ambiente Python con le versioni esatte delle dipendenze indicate dal server (`requirements.txt`);
- un servizio systemd isolato, che può scrivere solo nella propria cartella dati;
- la configurazione nginx per il dominio, con le risposte in streaming non bufferizzate.

Il backup comprende l'elenco dei client OAuth registrati, che non contiene credenziali né token.
