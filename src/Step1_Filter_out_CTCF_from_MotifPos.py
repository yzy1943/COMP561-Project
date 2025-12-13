f = open('factorbookMotifPos.txt', 'r')
w = open('Step1_filter_out_ctcf_from_chr1.txt', 'w')
for line in f:
    if 'CTCF' in line or 'CTCF-ext' in line:
        w.write(line)
f.close()
w.close()
print('done')