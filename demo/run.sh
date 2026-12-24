#!/bin/zsh
# Local settings for the demo builder. See demo/README.md.
#   demo/run.sh base <story> <lang>        build the base database of a story (once, or after an Odoo change)
#   demo/run.sh <story> <lang> [options]   rebuild one story in one language and take its pictures
#   demo/run.sh diagrams [id ...]          draw the schematic pictures, without a database
#   demo/run.sh marks                      redraw the marks of all pictures
set -e
here=${0:A:h}
export OWL_SOURCE=${OWL_SOURCE:-/Users/eyssen/GitHub/owl/eyssen-owl}
export DEMO_DATA=${DEMO_DATA:-$HOME/.cache/eyssen-docs-demo}
export DEMO_LEAFLET=${DEMO_LEAFLET:-/Users/eyssen/GitHub/odoo/odoo-enterprise-18/web_map/static/lib/leaflet}  # Leaflet 1.9.4 (BSD), for the maps
py=${DEMO_PYTHON:-/opt/homebrew/opt/python@3.12/bin/python3.12}
[[ $1 == diagrams ]] && exec $py $here/diagrams.py "${@:2}"
export PGHOST=${PGHOST:-localhost} PGPORT=${PGPORT:-5432} PGUSER=${PGUSER:-odoo} PYTHONDONTWRITEBYTECODE=1
export PGPASSWORD=${PGPASSWORD:-$(security find-generic-password -s odoo-local-pg -a odoo -w)}
mkdir -p $DEMO_DATA
if [[ $1 == base ]]; then
    read -r base mods < <($py -c 'import sys, yaml; s = yaml.safe_load(open(sys.argv[1])); print(s["base"], ",".join(s["modules"]))' $here/story/$2.yml)
    # Only the localization of this country: others would add their fields and options to the screens.
    typeset -A l10n=(en l10n_us,l10n_us_account hu l10n_hu es l10n_es ro l10n_ro)
    typeset -A code=(en en_US hu en_US,hu_HU es en_US,es_ES ro en_US,ro_RO)
    db=docdemo_base_${base}_$3
    dropdb --if-exists --force $db; rm -rf $DEMO_DATA/filestore/$db; createdb $db
    # Only an administrator of the server may enable this extension, and only this one demo database gets it.
    if grep -q '^extensions: \[vector\]' $here/story/$2.yml; then
        docker exec ${DEMO_PG_CONTAINER:-postgres-18.1} psql -U postgres -d $db -qc 'CREATE EXTENSION IF NOT EXISTS vector'
    fi
    exec nice -n 15 $py $OWL_SOURCE/odoo-bin -d $db -D $DEMO_DATA --db_host=$PGHOST --db_port=$PGPORT -r $PGUSER \
        --without-demo=all --load-language=$code[$3] -i $mods,$l10n[$3] \
        --no-http --max-cron-threads=0 --stop-after-init --log-level=error
fi
exec nice -n 10 $py $here/build.py "$@"
