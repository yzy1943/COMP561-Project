import sys

coords = []
needed = set()

with open("Step4_randomly_selecting_equal_number_of_examples.txt") as f:
    for line in f:
        p = line.strip().split()
        start = int(p[2])
        end = int(p[3])
        strand = p[6]
        score = float(p[-1])
        label = 0 if 'Negative' in line else 1
        
        coords.append((start, end, strand, score, label))
        for i in range(start + 1, end + 1):
            needed.add(i)

files = {
    'Buckle': 'hg19.Buckle.chr1.wig',
    'MGW': 'hg19.MGW.2nd.chr1.wig',
    'Opening': 'hg19.Opening.chr1.wig',
    'ProT': 'hg19.ProT.2nd.chr1.wig',
    'Roll': 'hg19.Roll.2nd.chr1.wig'
}

order = ['Buckle', 'MGW', 'Opening', 'ProT', 'Roll']
data = {k: {} for k in order}

for name in order:
    fname = files[name]
    curr_start = 0
    step = 1
    mode = 'fixed' 
    
    try:
        with open(fname) as f:
            for line in f:
                if line[0].isalpha():
                    if line.startswith('fixedStep'):
                        mode = 'fixed'
                        parts = line.split()
                        step = 1
                        for x in parts:
                            if x.startswith('start='):
                                curr_start = int(x.split('=')[1])
                            elif x.startswith('step='):
                                step = int(x.split('=')[1])
                    elif line.startswith('variableStep'):
                        mode = 'variable'
                    continue
                try:
                    if mode == 'fixed':
                        if curr_start in needed:
                            data[name][curr_start] = float(line)
                        curr_start += step
                    else:



                        p = line.split()
                        pos = int(p[0])
                        if pos in needed:
                            data[name][pos] = float(p[1])
                except:
                    pass
    except:
        pass

with open("project_training_set.csv", "w") as w:
    h = []
    for name in order:
        for i in range(15):
            h.append(f"{name}_{i}")
    h.append("PWM_Score")
    h.append("label")
    w.write(",".join(h) + "\n")
    
    for start, end, strand, score, label in coords:
        row = []
        for name in order:
            vals = []

            for i in range(start + 1, end + 1):
                vals.append(data[name].get(i, 0.0))
            
            if strand == '-':
                vals = vals[::-1]
            
            row.extend([str(v) for v in vals])
        
        row.append(f"{score:.2f}")
        row.append(str(label))
        w.write(",".join(row) + "\n")

print('done')