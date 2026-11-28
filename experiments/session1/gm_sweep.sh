#!/bin/bash
# usage: gm_sweep.sh mode alph parity maxL out
cd "$(dirname "$0")"
mode=$1; alph=$2; par=$3; maxL=$4; out=$5; : > $out
for b in 3 4 5 6 7 8 9 10 11 12 26; do for L in 2 3 4 5 6 7 8; do
  if [ $b -eq 26 ] && [ $L -gt 6 ]; then continue; fi
  if [ $L -gt $maxL ]; then continue; fi
  ./gm2 $b $L $mode $alph $par 0 | grep TOTAL >> $out
done; done
