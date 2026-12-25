#!/bin/bash
d="$(cd "$(dirname "$0")" && pwd)"
[ -n "$SEC_CONTACT" ] && python3 "$d/dl_us.py" || echo "SEC: skipped or failed"
[ -n "$FINLAB_API_TOKEN" ] && python3 "$d/dl_finlab.py" || echo "FinLab: skipped or failed"
