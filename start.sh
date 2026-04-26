#!/usr/bin/env bash
# Script de lancement complet EnergyOpt
# Lance à la fois le backend et le frontend

echo "🚀 Démarrage d'EnergyOpt..."

# Vérifier si Python est disponible
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 n'est pas installé ou n'est pas dans le PATH"
    exit 1
fi

# Aller dans le répertoire du projet
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Définir PYTHONPATH
export PYTHONPATH="$SCRIPT_DIR/src:$PYTHONPATH"

echo "📦 Vérification des dépendances..."
python3 -c "import fastapi, streamlit, pandas, numpy; print('✅ Dépendances OK')" || {
    echo "❌ Dépendances manquantes. Installez avec: pip install -e ."
    exit 1
}

echo ""
echo "🌐 Backend API disponible sur: http://127.0.0.1:8000"
echo "🖥️  Frontend disponible sur: http://localhost:8504"
echo ""
echo "💡 Utilisez Ctrl+C pour arrêter les services"
echo ""

# Fonction pour nettoyer les processus en arrière-plan
cleanup() {
    echo ""
    echo "🛑 Arrêt des services..."
    kill 0
    exit 0
}

# Capturer SIGINT (Ctrl+C)
trap cleanup SIGINT

# Lancer le backend en arrière-plan
echo "🔧 Démarrage du backend..."
python3 -m energyopt.main &
BACKEND_PID=$!

# Attendre un peu que le backend démarre
sleep 2

# Lancer le frontend
echo "🎨 Démarrage du frontend..."
streamlit run src/energyopt/frontend.py --server.port 8501 --server.address 0.0.0.0

# Attendre que les processus se terminent
wait
