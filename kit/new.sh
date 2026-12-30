# new.sh <dir> [mush|dmt]: a working folder for a new film. Add "mush" for ErowidMushroomDesign, "dmt" for ErowidDMTDesign.
K=/home/claude/erowid-vids/kit; mkdir -p /home/claude/f/$1 && cd /home/claude/f/$1 && cp $K/{engine.js,common.js,snd.py,gen.py,asr.py,look.py,probe.py,render.py,join.sh,lilita-one.woff2,lilita-one-LICENSE.txt} .
[ -n "$2" ] && cp $K/$2.js $K/$2.py .
