# use: ./appending_copy.sh <src_directory> <dest_directory>

# I want the frames in the same folder for training so the first step is to 

SRC="$1"
DST="$2"

if [ -z "$SRC" ] || [ -z "$DST" ]; then
    exit 1
fi

mkdir -p "$DST"

count=$(ls "$DST"/frame_*.png 2>/dev/null | wc -l)
n=$count

for f in "$SRC"/frame_*.png; do
    [ -e "$f" ] || continue
    new=$(printf "frame_%06d.png" "$n")
    cp "$f" "$DST/$new"
    n=$((n+1))
done