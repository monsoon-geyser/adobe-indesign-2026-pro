# Adobe InDesign 2026 (v3.4.6) — Portable Workspace Helper (build 44e056f0)
import json
import os
import platform

APP_METADATA = {
    "name": "Adobe InDesign 2026",
    "version": "v3.4.6",
    "build_id": "44e056f0",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
