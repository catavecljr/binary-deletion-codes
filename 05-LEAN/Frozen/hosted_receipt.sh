# Stream command starts and subprocess output into the hosted runner log. A runner
# shutdown can prevent the later artifact upload and exit-code record.
run() {
  local label=$1
  shift
  local -a statuses
  { printf '$ '; printf '%q ' "$@"; printf '\n'; } | tee -a "$out/commands.log"
  if "$@" 2>&1 | tee "$out/$label.log"; then
    statuses=(0 0)
  else
    statuses=("${PIPESTATUS[@]}")
  fi
  printf 'exit=%s log=%s.log\n' "${statuses[0]}" "$label" | tee -a "$out/commands.log"
  if ((statuses[1] != 0)); then
    printf 'writing %s.log failed (tee exit=%s)\n' "$label" "${statuses[1]}" >&2
    return "${statuses[1]}"
  fi
  return "${statuses[0]}"
}
