# new.sh <dir> [mush]: a working folder for a new film. Add "mush" for ErowidMushroomDesign.
K=/home/claude/erowid-vids/kit; mkdir -p /home/claude/f/$1 && cd /home/claude/f/$1 && cp $K/{engine.js,common.js,snd.py,gen.py,asr.py,look.py,render.py,join.sh,lilita-one.woff2,lilita-one-LICENSE.txt} .
[ "$2" = mush ] && cp $K/mush.js $K/mush.py .
