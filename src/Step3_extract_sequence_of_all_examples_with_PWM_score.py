import math
import sys

matrix = {}
f = open("factorbookMotifPwm.txt")
for line in f:
    parts = line.strip().split('\t')
    name = parts[0]
    av = [float(x) for x in parts[2].split(',') if x != '']
    cv = [float(x) for x in parts[3].split(',') if x != '']
    gv = [float(x) for x in parts[4].split(',') if x != '']
    tv = [float(x) for x in parts[5].split(',') if x != '']
    mat = []
    for i in range(len(av)):
        mat.append({'A': av[i], 'C': cv[i], 'G': gv[i], 'T': tv[i]})
    matrix[name] = mat
f.close()

f = open("chr1.fa")
f.readline()
genome = f.read().replace('\n', '').upper()
f.close()

def get_score(s, m):
    score = 0.0
    for i in range(min(len(s), len(m))):
        if s[i] == 'N': continue
        p = m[i].get(s[i], 0.0) + 1e-9
        score += math.log2(p / 0.25)
    return score

def rc(s):
    t = str.maketrans("ACGTN", "TGCAN")
    return s.translate(t)[::-1]

w = open("final_project_dataset.txt", "w")

f1 = open("Step1_filter_out_ctcf_from_chr1.txt")
for line in f1:
    p = line.strip().split()
    if len(p) < 7: continue
    chrom = p[1]
    start = int(p[2])
    end = int(p[3])
    name = p[4]
    strand = p[6]
    
    seq = genome[start:end]
    if strand == '-':
        seq = rc(seq)
        
    m = matrix['CTCF']
    if 'CTCF-ext' in name:
        m = matrix['CTCF-ext']
        
    sc = get_score(seq, m)
    w.write(line.strip() + "\t" + seq + "\t" + str(sc) + "\n")
f1.close()

try:
    f2 = open("Step2_filter_out_hard_negatives_from_both_strands_of_active_regions.txt")
    for line in f2:
        p = line.strip().split()
        chrom = p[1]
        start = int(p[2])
        end = int(p[3])
        strand = p[6]
        
        seq = genome[start:end]
        if strand == '-':
            seq = rc(seq)
            
        sc = get_score(seq, matrix['CTCF'])
        w.write(line.strip() + "\t" + seq + "\t" + str(sc) + "\n")
    f2.close()
except:
    pass

w.close()
print('done')