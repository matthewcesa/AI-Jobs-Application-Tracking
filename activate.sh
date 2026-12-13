# À charger avec : source activate.sh
if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate