#!/usr/bin/env python3
"""CLI wrapper to run drawing-templates-generator directly from the repository."""

import os
import sys

_SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from drawing_templates_generator.cli import generate_template

if __name__ == "__main__":
    generate_template()
