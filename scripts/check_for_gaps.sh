# use: ./check_for_gaps.sh <directory>

DIR="$1"

if [ -z "$DIR" ]; then
    exit 1
fi

shopt -s nullglob
files=("$DIR"/frame_*.txt "$DIR"/frame_*.png)

if [ ${#files[@]} -eq 0 ]; then
    exit 0
fi

numbers=()
for f in "${files[@]}"; do
    base=$(basename "$f")
    num=${base#frame_}
    num=${num%.*}
    numbers+=("$num")
done

IFS=$'\n' sorted=($(sort -n <<<"${numbers[*]}"))
unset IFS

prev=-1
gaps=()
for n in "${sorted[@]}"; do
    n=$((10#$n))
    prev=$((10#$prev))

    if [ $prev -ge 0 ]; then
        diff=$((n - prev))
        if [ $diff -gt 1 ]; then
            for ((i=prev+1; i<n; i++)); do
                gaps+=($i)
            done
        fi
    fi
    prev=$n
done

if [ ${#gaps[@]} -eq 0 ]; then
    echo "No gaps found. All frames are continuous."
else
    echo "Missing frames found:"
    for g in "${gaps[@]}"; do
        printf "frame_%06d\n" "$g"
    done
fi