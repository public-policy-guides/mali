#!/bin/bash
# Moissonnage JO Mali — ROBUSTE AUX COUPURES. Relançable à l'identique à tout moment :
# chaque étape du moteur ppg-corpus est idempotente/reprenable (base corpus_cache.db,
# sha256, FTS). Ce superviseur réessaie avec attente progressive en cas d'échec réseau.
#   ./moissonner.sh            # lance/reprend tout (sonder → telecharger → indexer → verifier)
# Journal : moissonnage.log à côté. Après une coupure ou un reboot : relancer, il reprend.
set -u
cd "$(dirname "$0")"
LOG=moissonnage.log
log(){ echo "[$(date '+%F %H:%M:%S')] $*" | tee -a "$LOG"; }
etape(){
  local nom="$1"; shift
  local essais=0 max=12 attente=60
  until "$@" >> "$LOG" 2>&1; do
    essais=$((essais+1))
    if [ "$essais" -ge "$max" ]; then log "$nom : abandon après $max essais"; return 1; fi
    log "$nom : échec (essai $essais/$max) — reprise dans ${attente}s"
    sleep "$attente"; [ "$attente" -lt 900 ] && attente=$((attente*2))
  done
  log "$nom : OK"
}
log "=== moissonnage (reprise idempotente) ==="
etape "sonder"      uv run ppg-corpus probe      --manifest corpus.yml || exit 1
etape "telecharger" uv run ppg-corpus download --manifest corpus.yml || exit 1
etape "indexer"     uv run ppg-corpus index     --manifest corpus.yml || exit 1
# verifier = un CONSTAT (code != 0 si citations non vérifiables), pas une panne : joué une fois
uv run ppg-corpus verify --manifest corpus.yml --citations sources/citations-jo.yml >> "$LOG" 2>&1; log "verifier : constat écrit (code $?)"
log "=== terminé ==="
