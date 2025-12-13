import random

pos = []
neg = []

f = open("Step3_combined_negative_and_positive_examples_with_sequence.txt")
for line in f:
    if 'Negative' in line:
        neg.append(line)
    else:
        pos.append(line)
f.close()

count = min(len(pos), len(neg))

random.shuffle(pos)
random.shuffle(neg)

final = pos[:count] + neg[:count]
random.shuffle(final)

w = open("Step4_randomly_selecting_equal_number_of_examples.txt", "w")
for line in final:
    w.write(line)
w.close()

print('done')