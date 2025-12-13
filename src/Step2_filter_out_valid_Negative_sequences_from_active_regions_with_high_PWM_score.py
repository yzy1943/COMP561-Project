import math
import pandas as pd
import sys

threshold = 2.0
if len(sys.argv) > 1:
    threshold = float(sys.argv[1])

matrix = [
    {'A': 0.054, 'C': 0.318, 'G': 0.566, 'T': 0.062}, {'A': 0.024, 'C': 0.646, 'G': 0.024, 'T': 0.306}, 
    {'A': 0.068, 'C': 0.042, 'G': 0.792, 'T': 0.098}, {'A': 0.042, 'C': 0.790, 'G': 0.062, 'T': 0.106}, 
    {'A': 0.000, 'C': 0.994, 'G': 0.000, 'T': 0.006}, {'A': 0.262, 'C': 0.666, 'G': 0.046, 'T': 0.026}, 
    {'A': 0.004, 'C': 0.618, 'G': 0.002, 'T': 0.376}, {'A': 0.000, 'C': 0.998, 'G': 0.002, 'T': 0.000}, 
    {'A': 0.032, 'C': 0.064, 'G': 0.008, 'T': 0.896}, {'A': 0.266, 'C': 0.090, 'G': 0.564, 'T': 0.080}, 
    {'A': 0.020, 'C': 0.344, 'G': 0.620, 'T': 0.016}, {'A': 0.080, 'C': 0.194, 'G': 0.044, 'T': 0.682}, 
    {'A': 0.010, 'C': 0.002, 'G': 0.976, 'T': 0.012}, {'A': 0.026, 'C': 0.066, 'G': 0.840, 'T': 0.068}, 
    {'A': 0.126, 'C': 0.594, 'G': 0.074, 'T': 0.206}
]

def score_seq(s):
    sc = 0.0
    for i in range(min(len(s), len(matrix))):
        if s[i] == 'N': continue
        p = matrix[i].get(s[i], 0.0) + 1e-9
        sc += math.log2(p / 0.25)
    return sc

def rc(s):
    t = str.maketrans("ACGTN", "TGCAN")
    return s.translate(t)[::-1]

f = open("chr1.fa")
f.readline()
genome = f.read().replace('\n', '').upper()
f.close()

forbidden = set()
f = open("Step1_filter_out_ctcf_from_chr1.txt")
for line in f:
    if line.startswith("#"): continue
    p = line.strip().split()
    if len(p) < 4: continue
    s, e = int(p[2]), int(p[3])
    for i in range(s - 25, e + 25):
        forbidden.add(i)
f.close()

df = pd.read_csv("wgEncodeRegTfbsClusteredV3.GM12878.merged.bed", sep='\t', header=None)
regions = df[df[0] == 'chr1']

out = []
count = 0
target = 17012

for r in regions.itertuples():
    if count >= target: break
    if r[3] > len(genome): continue
    
    sub = genome[r[2]:r[3]]
    for i in range(0, len(sub) - 15, 2):
        if count >= target: break
        
        s_fwd = sub[i:i+15]
        s_rev = rc(s_fwd)
        
        sc_fwd = score_seq(s_fwd)
        sc_rev = score_seq(s_rev)
        
        bst = '.'
        sc = -999.0
        
        if sc_fwd > sc_rev and sc_fwd > threshold:
            bst = '+'
            sc = sc_fwd
        elif sc_rev > sc_fwd and sc_rev > threshold:
            bst = '-'
            sc = sc_rev
            
        if bst != '.':
            gs = r[2] + i
            ge = gs + 15
            mid = (gs + ge) // 2
            
            if mid not in forbidden:
                out.append(f"Neg_{count+1}\tchr1\t{gs}\t{ge}\tNegative\t{sc:.4f}\t{bst}")
                count += 1

w = open("Step2_filter_out_hard_negatives_from_both_strands_of_active_regions.txt", "w")
for line in out:
    w.write(line + "\n")
w.close()

print('done')