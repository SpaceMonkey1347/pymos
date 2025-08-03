#!/bin/bash

SCRIPT_PATH="$(realpath "$0")"
SCRIPT_DIR="$(dirname "$SCRIPT_PATH")"
VENV_DIR="$SCRIPT_DIR/venv"

# import pymos into your script and replace "pymos.py" with "your_script.py"
"$VENV_DIR/bin/python3" pymos.py
