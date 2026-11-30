# Mozilla Firefox (v3.8.1) — Portable Workspace Helper (build bcf8e110)
import json
import os
import platform

APP_METADATA = {
    "name": "Mozilla Firefox",
    "version": "v3.8.1",
    "build_id": "bcf8e110",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
