# new.sh <dir> [mush|aya|dmt]: a working folder for a new film. Add "mush" for ErowidMushroomDesign, "aya" for ErowidAyahuascaDesign, "dmt" for ErowidDMTDesign.
K=/home/claude/erowid-vids/kit; mkdir -p /home/claude/f/$1 && cd /home/claude/f/$1 && cp $K/{engine.js,common.js,snd.py,gen.py,asr.py,look.py,probe.py,render.py,join.sh,lilita-one.woff2,lilita-one-LICENSE.txt} .
[ "$2" = mush ] && cp $K/mush.js $K/mush.py .
[ "$2" = dmt ] && cp $K/dmt.js $K/dmt.py .
[ "$2" = aya ] && cp $K/aya.js $K/aya.py $K/mush.py .
true
