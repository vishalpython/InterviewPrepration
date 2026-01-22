#!/usr/bin/env bash
set -e
ROOT="${1:-$HOME/interview-prep}"
mkdir -p "$ROOT"/{algos/solved,python_utils/packaging_example/src,django_app/src,flask_service/app,genai/prompts,system_design/diagrams,interviews/recordings,docs}
echo "Workspace created at $ROOT"
