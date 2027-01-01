#!/usr/bin/env bash
# Ships a revision Buildboard has passed, which the operator checks first
# (docs/deployment.md). It owns the alert window for the whole
# operation, including the host's fallback to the previous image.
# Exit 4: the release is live and healthy, but its alert window could not be ended.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ "${1:-}" = --help ]; then
  echo 'Usage: scripts/deploy.sh --config FILE --revision SHA [--dry-run]'
  exit 0
fi
CONFIG='' REVISION='' DRY_RUN=0
while [ "$#" -gt 0 ]; do
  case "$1" in
    --config) CONFIG=${2:?Missing configuration file}; shift 2 ;;
    --revision) REVISION=${2:?Missing revision}; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    *) echo 'Usage: scripts/deploy.sh --config FILE --revision SHA [--dry-run]' >&2; exit 2 ;;
  esac
done
[ -n "$CONFIG" ] && [[ "$REVISION" =~ ^[0-9a-f]{40}$ ]] || exit 2
mkdir -p "$ROOT/tmp/logs"
LOG="$ROOT/tmp/logs/deploy-$(date -u +%Y%m%dT%H%M%SZ).log"
printf '%s\n' "$LOG"
exec >> "$LOG" 2>&1
# Deploys took 7-8 minutes on 26 December 2026 and a fallback adds at most two.
WINDOW_MINUTES=30
WINDOW_OPEN=0
APPLYING=0
COMPLETE=0
WORK=''
event() { printf '{"timestamp":"%s","severity":"%s","label":"%s"%s}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$1" "$2" "${3:-}"; }
# Ends the window after success, and after a failure too so that anything still
# broken alerts at once. The deployment's own failure stays the exit status.
# While the host may still be replacing the container, its window is left to expire.
# bash 3.2 reports status 0 here after a failed source or ${X:?}, hence COMPLETE.
finish() {
  local status=$1 window=0
  trap - EXIT
  trap '' INT TERM
  if [ "$APPLYING" -eq 1 ]; then cat "$WORK/applied.log"; fi
  if [ -n "$WORK" ]; then rm -rf -- "$WORK"; fi
  if [ "$status" -eq 0 ] && [ "$COMPLETE" -eq 0 ]; then status=1; fi
  if [ "$status" -ne 0 ]; then event ERROR deploy-failed ",\"status\":$status,\"line\":$2"; fi
  if [ "$APPLYING" -eq 1 ]; then
    event ERROR alert-window-left-to-expire ",\"expiresWithinMinutes\":$WINDOW_MINUTES"
  elif [ "$WINDOW_OPEN" -eq 1 ]; then
    bash scripts/alert-window.sh end --identity "$IDENTITY" || window=$?
    if [ "$window" -eq 0 ]; then
      event INFO alert-window-ended
    else
      event ERROR alert-window-end-failed ",\"status\":$window,\"expiresWithinMinutes\":$WINDOW_MINUTES"
      if [ "$status" -eq 0 ]; then status=4; fi
    fi
  fi
  exit "$status"
}
trap 'finish "$?" "$LINENO"' EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
cd "$ROOT"
unset DEPLOY_SERVER DEPLOY_DIR DEPLOY_PROJECT DEPLOY_DOMAIN DEPLOY_IDENTITY DEPLOY_KNOWN_HOSTS DEPLOY_FINGERPRINT
# shellcheck source=/dev/null
source "$CONFIG"
: "${DEPLOY_SERVER:?}" "${DEPLOY_DIR:?}" "${DEPLOY_PROJECT:?}" "${DEPLOY_DOMAIN:?}"
: "${DEPLOY_IDENTITY:?}" "${DEPLOY_KNOWN_HOSTS:?}" "${DEPLOY_FINGERPRINT:?}"
[[ "$DEPLOY_SERVER" =~ ^root@[0-9.]+$ ]] && [[ "$DEPLOY_DIR" =~ ^/opt/[a-zA-Z0-9_-]+$ ]] &&
  [[ "$DEPLOY_PROJECT" =~ ^[a-zA-Z0-9_-]+$ ]] && [[ "$DEPLOY_DOMAIN" =~ ^[a-zA-Z0-9.-]+$ ]] || exit 2
[ "$(git rev-parse HEAD)" = "$REVISION" ] || { echo 'Checkout does not match the verified revision'; exit 1; }
[ -z "$(git status --porcelain --untracked-files=no)" ] || { echo 'Tracked source is dirty'; exit 1; }
IDENTITY="$ROOT/$DEPLOY_IDENTITY" KNOWN="$ROOT/$DEPLOY_KNOWN_HOSTS"
[ "$(ssh-keygen -lf "$IDENTITY" -E sha256 | awk '{print $2}')" = "$DEPLOY_FINGERPRINT" ] || { echo "Deployment public key fingerprint mismatch; expected $DEPLOY_FINGERPRINT"; exit 1; }
[ "$(ssh-keygen -lf "$KNOWN" -E sha256 | awk '{print $2}')" = 'SHA256:BC+iVb0Dg/eVNJX1OFB5psoK5dSRMMaA5WREYdlhshM' ] || { echo 'Production host key fingerprint mismatch'; exit 1; }
ssh-add -l -E sha256 | awk '{print $2}' | grep -qxF "$DEPLOY_FINGERPRINT" || { echo "Required deployment identity is not loaded: $DEPLOY_FINGERPRINT"; exit 1; }
event INFO deploy-validated ",\"revision\":\"$REVISION\",\"identity\":\"$DEPLOY_FINGERPRINT\""
window_start=(bash scripts/alert-window.sh start --identity "$IDENTITY" --minutes "$WINDOW_MINUTES" --reason "release $REVISION")
if [ "$DRY_RUN" -eq 1 ]; then
  "${window_start[@]}" --dry-run
  COMPLETE=1
  exit 0
fi
ssh_args=(-F /dev/null -o BatchMode=yes -o ConnectTimeout=20 -o ControlMaster=no -o ControlPath=none
  -o IdentitiesOnly=yes -o PreferredAuthentications=publickey -o PasswordAuthentication=no
  -o KbdInteractiveAuthentication=no -o ForwardAgent=no -o StrictHostKeyChecking=yes
  -o HostKeyAlgorithms=ssh-ed25519 -o GlobalKnownHostsFile=/dev/null -o "UserKnownHostsFile=$KNOWN"
  -o UpdateHostKeys=no -o ServerAliveInterval=15 -o ServerAliveCountMax=3 -i "$IDENTITY")
WORK=$(mktemp -d "$ROOT/tmp/deploy.XXXXXXXX")
git archive --format=tar "$REVISION" > "$WORK/source.tar"
RELEASE="$DEPLOY_DIR/releases/$REVISION"
# The first effect, marked open beforehand so an interrupted start is still ended.
# Only a rejected request (2) certainly muted nothing: a failed or timed-out
# deploy-mute.py, or a lost connection, may have left a mute.
WINDOW_OPEN=1
"${window_start[@]}" || {
  status=$?
  if [ "$status" -eq 2 ]; then WINDOW_OPEN=0; fi
  event ERROR alert-window-start-failed ",\"status\":$status"
  exit "$status"
}
event INFO alert-window-started ",\"minutes\":$WINDOW_MINUTES"
ssh "${ssh_args[@]}" "$DEPLOY_SERVER" "install -d -m 755 '$RELEASE'"
scp -q "${ssh_args[@]}" "$WORK/source.tar" "$DEPLOY_SERVER:$RELEASE/source.tar"
# A committed file avoids Docker consuming an SSH stdin script. The host half runs
# on if ssh loses its connection (255) or is killed, so only its own exit settles it.
APPLYING=1
if ssh -n "${ssh_args[@]}" "$DEPLOY_SERVER" \
  "tar -xf '$RELEASE/source.tar' -C '$RELEASE' && bash '$RELEASE/scripts/deploy-apply.sh' '$REVISION' '$DEPLOY_DIR' '$DEPLOY_PROJECT' '$DEPLOY_DOMAIN'" > "$WORK/applied.log" 2>&1; then
  APPLYING=0
else
  status=$?
  if [ "$status" -le 128 ]; then
    APPLYING=0
    cat "$WORK/applied.log"
  fi
  exit "$status"
fi
cat "$WORK/applied.log"
grep -qxF "APPLIED $REVISION" "$WORK/applied.log"
# The host checked health and the public site before writing its receipt. Read the
# result back before lifting the mute.
LIVE=$(ssh -n "${ssh_args[@]}" "$DEPLOY_SERVER" "cat '$DEPLOY_DIR/DEPLOYED_SHA' && docker inspect -f '{{.State.Health.Status}} {{index .Config.Labels \"org.opencontainers.image.revision\"}}' side-badger-website-me")
[ "$LIVE" = "$REVISION"$'\n'"healthy $REVISION" ] || { printf 'Live release differs from %s:\n%s\n' "$REVISION" "$LIVE"; exit 1; }
event INFO deploy-complete ",\"revision\":\"$REVISION\""
COMPLETE=1
