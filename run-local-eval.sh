#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p .offline-home
exec env -i HOME="$PWD/.offline-home" PATH="/usr/bin:/bin" PYTHONDONTWRITEBYTECODE=1 OTEL_SDK_DISABLED=true LITELLM_OFFLINE_MODE=true LITELLM_LOCAL_MODEL_COST_MAP=true .venv-alk/bin/python alk_eval.py
