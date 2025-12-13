f = open('project_training_set.csv')
lines = f.readlines()
f.close()

header = lines[0]
data = lines[1:]

split = int(len(data) * 0.8)

w1 = open('training_set_Shape&PWM.csv', 'w')
w1.write(header)
for line in data[:split]:
    w1.write(line)
w1.close()

w2 = open('testing_set_Shape&PWM.csv', 'w')
w2.write(header)
for line in data[split:]:
    w2.write(line)
w2.close()

print('done')