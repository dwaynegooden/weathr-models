#!/bin/bash
# Packs ~/wm/out/bins into standalone ustar parts of at most 1,000,000,000 bytes of payload each.
set -euo pipefail
cd ~/wm/out
rm -rf rel && mkdir rel
LIMIT=1000000000
part=1; sum=0; : > rel/list1
for f in $(ls bins | LC_ALL=C sort); do
  s=$(stat -c %s "bins/$f")
  if [ $sum -gt 0 ] && [ $((sum + s)) -gt $LIMIT ]; then part=$((part+1)); sum=0; : > rel/list$part; fi
  echo "$f" >> rel/list$part; sum=$((sum + s))
done
for i in $(seq 1 $part); do
  tar --format=ustar --sort=name --mtime='2026-11-26 00:00:00Z' --owner=0 --group=0 --numeric-owner \
      -C bins -cf rel/sd15-mediapipe-fp16.part$i.tar -T rel/list$i
done
rm rel/list*
cd rel && sha256sum *.tar > SHA256SUMS && cat SHA256SUMS && ls -l
