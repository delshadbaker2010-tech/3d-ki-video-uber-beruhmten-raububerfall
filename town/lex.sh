# lex.sh <kokoro dir>: adds our missing words to the pronunciation list
while IFS= read -r l; do grep -q "^${l%% *} " "$1/lexicon-us-en.txt" || echo "$l" >> "$1/lexicon-us-en.txt"; done < "$(dirname "$0")/lexicon_extra.txt"
