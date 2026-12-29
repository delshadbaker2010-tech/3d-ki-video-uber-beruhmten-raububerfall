cd "$(dirname "$0")"; rm -f out/fly/*/*.lock; for i in 1 2 3; do python3 flight.py full $* & done >out/fly/log 2>&1; wait; ls out/fly/*/ | grep -cE '^[0-9]{5}\.jpg$'
