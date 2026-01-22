#!/usr/bin/env bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
echo "Virtualenv created and activated. Install requirements per subproject as needed."
