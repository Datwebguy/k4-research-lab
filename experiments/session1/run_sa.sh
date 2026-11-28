#!/bin/bash
cd "$(dirname "$0")"
# L<=5 all bases<=12 done separately (hc2_L5.out). Here: L=6 full, L=7 1/20 sample, L=8 (b<=8) 1/10 sample, base26 L<=5 1/20
awk '$3==6' surv_L6.txt | ./hc2 quad.bin 3 -4.8 > hc2_L6.out 2>&1
(for b in 3 4 5 6 7 8 9 10 11 12; do ./gm2b $b 7 0 0 0 -1 | grep ^S; done) | awk 'NR%20==0' | ./hc2 quad.bin 3 -4.8 > hc2_L7s.out 2>&1
(for b in 3 4 5 6 7 8; do ./gm2b $b 8 0 0 0 -1 | grep ^S; done) | awk 'NR%10==0' | ./hc2 quad.bin 3 -4.8 > hc2_L8s.out 2>&1
(for L in 3 4 5; do ./gm2b 26 $L 0 0 0 -1 | grep ^S; done) | awk 'NR%20==0' | ./hc2 quad.bin 3 -4.8 > hc2_b26s.out 2>&1
