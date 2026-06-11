from employes import Employes
import csv

def read_from_csv(file_name="employees_data_enhanced.csv"):
    with open(file_name,'r') as f:
        data = csv.DictReader(f)
        # read data in row and clomun 
        for row in data:
            name = row["name"]
            age = row["age"]
            deparment  = row["job_title"]
            phone = row["phone"]
            bank_account = row["bank_account"]
            hours_worked = row["hours_worked"]
            hours_rate = row["hour_rate"]
            Employes.employes_list.extend([name , age , deparment , phone , bank_account , hours_worked , hours_rate])
            

    return True



