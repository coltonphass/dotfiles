#!/usr/bin/env bash
IFS=', ' read -r use temp used total < <(nvidia-smi --query-gpu=utilization.gpu,temperature.gpu,memory.used,memory.total --format=csv,noheader,nounits 2>/dev/null)
[[ $use =~ ^[0-9]+$ ]] || { echo '{"text":"GPU --"}'; exit 0; }
printf '{"text":"GPU %s%%","tooltip":"%s°C\\nVRAM %s / %s MiB"}\n' "$use" "${temp%.*}" "$used" "$total"
