#!/usr/bin/env python3
"""Ponto de entrada: python3 ferramentas/tradutor_contextual/tradutor.py <comando> … (ver README.md)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tc.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
