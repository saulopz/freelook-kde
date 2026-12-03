#!/bin/sh
# Kept for the commands of earlier versions; use tools/freelook-panels.
#
#   tools/try-panel.sh <layout>          = freelook-panels layout <layout>
#   tools/try-panel.sh --list            = freelook-panels layouts
#   tools/try-panel.sh --restore [dir]   = freelook-panels load original (or dir)
#
# SPDX-FileCopyrightText: 2026 Saulo Popov Zambiasi <saulo.popov.zambiasi@ufsc.br>
# SPDX-License-Identifier: GPL-3.0-or-later
set -e
PANELS="$(cd "$(dirname "$0")" && pwd)/freelook-panels"

case "$1" in
    ""|-h|--help) sed -n '2,6p' "$0" | sed 's/^# \{0,1\}//' ;;
    --list)       exec "$PANELS" layouts ;;
    --restore)    exec "$PANELS" load "${2:-original}" ;;
    *)            exec "$PANELS" layout "$1" ;;
esac
