#!/bin/bash

#=================================================
# FUNZIONI COMUNI
#=================================================

log_file="/var/log/$app/$app.log"

# Scarica server e libreria (verificati con sha256 dal manifest) e crea da zero
# l'ambiente Python con le versioni bloccate in requirements.txt
_installa_server() {
    ynh_setup_source --dest_dir="$install_dir/sorgenti/server" --full_replace
    ynh_setup_source --source_id=libreria --dest_dir="$install_dir/sorgenti/libreria" --full_replace

    ynh_safe_rm "$install_dir/venv"
    python3 -m venv "$install_dir/venv"
    local pip=("$install_dir/venv/bin/pip" --no-cache-dir --disable-pip-version-check --quiet)
    "${pip[@]}" install --requirement "$install_dir/sorgenti/server/requirements.txt"
    "${pip[@]}" install --no-deps "$install_dir/sorgenti/libreria" "$install_dir/sorgenti/server"
    "$install_dir/venv/bin/pip" check
}

# Il codice appartiene a root: il servizio lo può leggere ma non modificare
_permessi() {
    chown -R "root:$app" "$install_dir"
    chmod -R u=rwX,g=rX,o= "$install_dir"
    chown -R "$app:$app" "$data_dir"
    chmod 750 "$data_dir"
}

_scrivi_configurazione() {
    ynh_config_add --template="bilanciomcp.env" --destination="$install_dir/bilanciomcp.env"
    chown "root:$app" "$install_dir/bilanciomcp.env"
    chmod 640 "$install_dir/bilanciomcp.env"
}

_configura_sistema() {
    ynh_config_add_nginx
    ynh_config_add_systemd
    ynh_config_add_logrotate
    yunohost service add "$app" --description="Server MCP per AGESCI Tool Bilancio" --log="$log_file"
}

_avvia() {
    ynh_systemctl --service="$app" --action="restart" --wait_until="Application startup complete" --log_path="$log_file"
}
