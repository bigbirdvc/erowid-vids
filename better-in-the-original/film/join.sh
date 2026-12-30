ffmpeg -y -v error -f concat -safe 0 -i list.txt -i sound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
