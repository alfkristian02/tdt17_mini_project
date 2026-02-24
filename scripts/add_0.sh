n=1
for f in $(ls frame_*.png | sort); do
    new=$(printf "frame_%06d.png" "$n")
    mv "$f" "$new"
    n=$((n+1))
done