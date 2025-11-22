import csv

# Define the CSV file name
csv_file_path = 'testdata.csv'

# Prepare header and 50 rows of test data
header = ['id', 'input_data', 'expected_output']
rows = []
for i in range(1, 51):
    rows.append([i, f"Test input {i}", f"Expected result {i}"])

# Write to CSV file
with open(csv_file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(header)  # Write the header row
    writer.writerows(rows)   # Write data rows

print(f"CSV test data file '{csv_file_path}' created with {len(rows)} entries.")
