import csv

with open('data/sample.csv', 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

with open('processed.csv', 'w') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print('Processing done!')

