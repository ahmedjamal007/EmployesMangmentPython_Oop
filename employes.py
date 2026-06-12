from datetime import datetime
import calendar 
from read_from_csv import read_from_csv
class Employes:
    today = datetime.now()
    employes_list = []
    def __init__(self,name,age,deparment,phone,bank_account,hours_worked=8,hours_rate=10,take_day_off = False):
 
        self.name = name
        self.age = age
        self.deparment = deparment
        self.hours_worked = hours_worked
        self.hours_rate = hours_rate
        self.take_day_off = take_day_off
        self.off_days = 0
        self.id = self.set_employe_id()
        self.phone = phone
        self.bank_account = bank_account

        if self.take_day_off:
            self.off_days = int(input("how many days take it off?: "))
            self.worked_days = calendar.monthrange(datetime.now().year, datetime.now().month)[1] - self.off_days
        self.worked_days = calendar.monthrange(datetime.now().year, datetime.now().month)[1] 

        Employes.employes_list.append(self)
    def __str__(self):
        return self.name

    def __repr__(self):
        return f"{self.id}:{self.name}"
    
    def get_salary(self):
        self.salary_per_day = self.hours_worked * self.hours_rate
        return self.salary_per_day * self.worked_days
    
    def add_employs_from_csv(self):

        data_in_dict = read_from_csv()
        
        for data in data_in_dict:
            name = data['name']
            age = data['age']
            deparment = data['job_title']
            phone = data['phone']
            bank_account = data['bank_account']
            hours_worked = int(data['hours_worked'])
            hour_rate = float(data['hour_rate'])
            # filter and delete the employe if it exist in the list
            for employe in Employes.employes_list:
                if employe.name == name and employe.age == age and employe.deparment == deparment:
                    Employes.employes_list.remove(employe)
            Employes(name,age,deparment,phone,bank_account,hours_worked,hour_rate)

    def set_employe_id(self):
        if len(Employes.employes_list) == 0:
            return 1
        return Employes.employes_list[-1].id + 1
    
    def return_all_employes(self):
        for i in Employes.employes_list:
            print(i)



class EmployeManger(Employes):
    def __init__(self,*args,authrty_level=1,**kwargs):
        super().__init__(*args,**kwargs)
        self.authrty_level = authrty_level

    def get_salary(self):
        return super().get_salary() * 1.5
    

    
    def get_employes_by_department(self,department):
        employes_in_department = []
        for employe in Employes.employes_list:
            if employe.deparment == department:
                employes_in_department.append(employe)
        return employes_in_department
    
    def get_employes_by_id(self,id):
        for employe in Employes.employes_list:
            if employe.id == id:
                return employe
        return "employe not found"
    
    def delete_employe_by_id(self,id):
        emp = self.get_employes_by_id(id)
        if emp != "employe not found":
            Employes.employes_list.remove(emp)
            return f"employe with id {id} has been deleted"
        return False
    
    def raise_emp_salary(self,id,amount):
        if self.authrty_level >= 2:
            emp = self.get_employes_by_id(id)
            if emp != "employe not found":
                emp.hours_rate += amount
                return f"employe with id {id} has been raised by {amount}"
            return False
        return "you don't have the authority to raise salary"
    
    def reduce_emp_salary(self,id,amount):
        if self.authrty_level >= 2:
            emp = self.get_employes_by_id(id)
            if emp != "employe not found":
                emp.hours_rate -= amount
                return f"employe with id {id} has been reduced by {amount}"
            return False
        return "you don't have the authority to reduce salary"
    
    def delete_department(self,department):
        if self.authrty_level >= 4:
            for employe in Employes.employes_list:
                if employe.deparment == department:
                    Employes.employes_list.remove(employe)
            return f"department {department} has been deleted"
        return "you don't have the authority to delete department"
    
    def get_high_salarys_by_department(self,department):
        employes_in_department = self.get_employes_by_department(department)
        high_salarys = employes_in_department[0].get_salary()

        for employe in employes_in_department:
            if employe.get_salary() > high_salarys:
                high_salarys = employe.get_salary()

        return high_salarys
    
    def get_low_salarys_by_department(self,department):
        employes_in_department = self.get_employes_by_department(department)
        low_salarys = employes_in_department[0].get_salary()

        for employe in employes_in_department:
            if employe.get_salary() < low_salarys:
                low_salarys = employe.get_salary()

        return low_salarys
    

alboss = EmployeManger("alboss",30,"HR","1234567890","1234567890",authrty_level=4)
print(alboss.get_salary())
print(alboss.get_employes_by_department("Accountant"))
print(alboss.get_employes_by_id(1))
print(alboss.raise_emp_salary(1,5))
print(alboss.reduce_emp_salary(1,2))
print(alboss.delete_employe_by_id(1))
print(alboss.delete_department("Accountant"))

