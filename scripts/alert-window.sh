#!/usr/bin/env bash
# Mutes this site's production alerts for a planned interruption, through the
# estate's deploy-mute.py on tools. deploy.sh calls it for every Jenkins deploy;
# an operator calls it for manual work on the container.
#
# The unit is fixed: a caller can never mute another application or environment.
# The command sent is the same for both callers. Jenkins' deployment key reaches
# only this unit through a forced command on tools; an operator uses their own key.
set -euo pipefail

readonly TOOLS=root@87.106.56.210
readonly MUTE=/opt/snowmonkey-tools/scripts/deploy-mute.py
readonly UNIT='side-badger-website production'
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
readonly ROOT

usage() {
  cat <<'USAGE'
Usage: scripts/alert-window.sh start --identity FILE --minutes N --reason TEXT [--dry-run]
       scripts/alert-window.sh end --identity FILE [--dry-run]

start      mute side-badger-website production for N minutes (1-120). If it fails,
           do not start the work. It replaces a window that is already open.
end        lift the mute once the site is healthy. Waits up to 5 minutes for alerts
           that began under it to clear; one still firing then emails as usual.
--identity SSH key to use: a private key, or the public half of one in ssh-agent.
--reason   release or task reference: letters, digits, spaces and . _ : / -
--dry-run  print the command without contacting tools.

Example: scripts/alert-window.sh start --identity ~/.ssh/id_rsa --minutes 15 --reason 'manual restart'
Prints the mute script's response, starting with its audit-log path on tools.
Exit 0 success, 1 the mute script failed, 2 invalid usage. Anything else, such as
ssh's 255, means its answer was lost and the mute may have changed.
USAGE
}

invalid() {
  printf '%s\n' "$1" >&2
  usage >&2
  exit 2
}

main() {
  local action=${1:-} identity='' minutes='' reason='' dry_run=0 command
  case "$action" in
    --help) usage; exit 0 ;;
    start | end) shift ;;
    *) invalid 'Expected start or end' ;;
  esac
  while [ "$#" -gt 0 ]; do
    case "$1" in
      --dry-run) dry_run=1; shift; continue ;;
      --identity | --minutes | --reason) [ "$#" -ge 2 ] || invalid "Missing value for $1" ;;
      *) invalid "Unknown option $1" ;;
    esac
    case "$1" in
      --identity) identity=$2 ;;
      --minutes) minutes=$2 ;;
      --reason) reason=$2 ;;
    esac
    shift 2
  done
  [ -f "$identity" ] || invalid 'An existing --identity file is required'
  command="$MUTE $action $UNIT"
  if [ "$action" = start ]; then
    [[ "$minutes" =~ ^[1-9][0-9]{0,2}$ ]] && [ "$minutes" -le 120 ] || invalid '--minutes must be 1-120'
    # This character set keeps the single-quoted reason inert in the remote shell.
    [[ "$reason" =~ ^[A-Za-z0-9][A-Za-z0-9\ ._:/-]{0,199}$ ]] || invalid 'Invalid --reason'
    command="$command --minutes $minutes --reason '$reason'"
  else
    [ -z "$minutes$reason" ] || invalid 'end takes no --minutes or --reason'
  fi
  if [ "$dry_run" -eq 1 ]; then
    printf 'Would run on %s: %s\n' "$TOOLS" "$command"
    return
  fi
  ssh -n -F /dev/null -o BatchMode=yes -o ConnectTimeout=20 -o ControlMaster=no -o ControlPath=none \
    -o IdentitiesOnly=yes -o PreferredAuthentications=publickey -o PasswordAuthentication=no \
    -o KbdInteractiveAuthentication=no -o ForwardAgent=no -o StrictHostKeyChecking=yes \
    -o HostKeyAlgorithms=ssh-ed25519 -o GlobalKnownHostsFile=/dev/null \
    -o "UserKnownHostsFile=$ROOT/deploy/tools_known_hosts" -o UpdateHostKeys=no \
    -o ServerAliveInterval=15 -o ServerAliveCountMax=3 -i "$identity" "$TOOLS" "$command"
}

main "$@"
