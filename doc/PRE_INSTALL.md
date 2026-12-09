Il servizio va installato su un **dominio o sottodominio dedicato** (per esempio `bilancio.esempio.it`), perché il protocollo di accesso (OAuth) richiede alcuni indirizzi nella radice del dominio. Prima dell'installazione aggiungi il dominio in YunoHost (Domini → Aggiungi dominio), configura il DNS e installa il certificato Let's Encrypt.

L'app è pubblica (gruppo "visitatori") e non si può rendere privata: gli assistenti IA non possono passare dal login di YunoHost. La protezione è data dall'accesso con le credenziali di Tool Bilancio.
