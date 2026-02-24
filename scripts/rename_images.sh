# Use: ./rename_images.sh <directory> <shift_amount>

# All the images was skewed 1 or 2 frames (image_1 = label_0)
# So this script to correct that for all the datasets

DIR="$1"
SHIFT="$2"

if [[ -z "$DIR" || -z "$SHIFT" ]]; then
    exit 1
fi

cd "$DIR" || exit 1

FILES=(frame_*.png)
if [[ ${#FILES[@]} -eq 0 ]]; then
    exit 1
fi

if (( SHIFT > 0 )); then
    FILES_SORTED=($(printf "%s\n" "${FILES[@]}" | sort -r))
else
    FILES_SORTED=($(printf "%s\n" "${FILES[@]}" | sort))
fi

for f in "${FILES_SORTED[@]}"; do
    NUM=$(echo "$f" | grep -oE '[0-9]{6}')
    NEWNUM=$((10#$NUM + SHIFT))

    NEWNUM_PADDED=$(printf "%06d" "$NEWNUM")
    mv "$f" "frame_${NEWNUM_PADDED}.png"
done
