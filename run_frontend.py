#!/usr/bin/env python3
"""
Script de lancement du frontend Streamlit multi-pages pour EnergyOpt
"""
import subprocess
import sys
import os

# Ajouter le répertoire src au PYTHONPATH
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

def run_frontend():
    """Lance l'interface Streamlit multi-pages"""
    cmd = [
        sys.executable, '-m', 'streamlit', 'run',
        'src/energyopt/frontend.py',
        '--server.port', '8504',
        '--server.address', '0.0.0.0',
        '--theme.base', 'light'
    ]
    subprocess.run(cmd, cwd=os.path.dirname(__file__))

if __name__ == "__main__":
    run_frontend()
