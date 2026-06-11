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
        return f"${self.salary_per_day * self.worked_days}"
    
    def set_employe_id(self):
        if len(Employes.employes_list) == 0:
            return 1
        return Employes.employes_list[-1].id + 1
        
    def return_all_employes(self):
        for i in Employes.employes_list:
            print(i)



ahmed = Employes('ahmed',22,'sw',6,15,10,10)
print(ahmed.get_salary())
print(ahmed.id)
            
sara = Employes('sara',22,'sw',2313213,1231,10,5)
print(sara.id)
print(sara.get_salary())
"""
APRIL 30 DAYS THEN THE WORKED DAY WILL BY 30//7
MARCH 29 DAYS THEN THE WORKED DAY AILL BY 23    
SETMEPER 31 DAYS THEN THE WORKED DAY WILL BY 21

"""
read_from_csv()
print(sara.employes_list)