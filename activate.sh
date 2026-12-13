# À charger avec : source activate.sh
PY="/c/Users/Matthew/AppData/Local/Programs/Python/Python313/python.exe"
OLLAMA="/c/Users/Matthew/AppData/Local/Programs/Ollama/ollama.exe"
MODEL="qwen2.5:7b"

# 1. Environnement virtuel
if [ ! -f .venv/Scripts/activate ]; then
  "$PY" -m venv .venv
fi
source .venv/Scripts/activate

# 2. Bibliothèques
if ! python -c "import pydantic, ollama" 2>/dev/null; then
  python -m pip install pydantic ollama
fi

# 3. Serveur Ollama
if [ ! -f "$OLLAMA" ]; then
  echo "Ollama introuvable : $OLLAMA"
  return 1
fi
if ! curl -s http://localhost:11434 >/dev/null; then
  echo "Démarrage d'Ollama..."
  "$OLLAMA" serve >/dev/null 2>&1 &
  sleep 5
fi

# 4. Modèle
if ! "$OLLAMA" list | grep -q "$MODEL"; then
  "$OLLAMA" pull "$MODEL"
fi

echo "Prêt."