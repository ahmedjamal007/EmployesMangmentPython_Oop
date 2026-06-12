import csv

def read_from_csv(file_name="employees_data_enhanced.csv"):
    with open(file_name,'r') as f:
        data = csv.DictReader(f)
        return [row for row in data]


