from datetime import datetime
import calendar 
class Employes:
    today = datetime.now()
    def __init__(self,name,age,deparment,hours_worked=8,hours_rate=10,take_day_off = False):
        self.name = name
        self.age = age
        self.deparment = deparment
        self.hours_worked = hours_worked
        self.hours_rate = hours_rate
        self.take_day_off = take_day_off
        self.off_days = 0
        if self.take_day_off:
            self.off_days = int(input("how many days take it off?: "))
            self.worked_days = calendar.monthrange(datetime.now().year, datetime.now().month)[1] - self.off_days
        self.worked_days = calendar.monthrange(datetime.now().year, datetime.now().month)[1] 
    def get_salary(self):
        print(self.worked_days)
        salary_per_day = self.hours_worked * self.hours_rate
        salary_per_mounth = self.worked_days* salary_per_day
        return f"${salary_per_mounth}"
        




ahmed = Employes('ahmed',22,'sw',6,15)
print(ahmed.get_salary())
            

"""
APRIL 30 DAYS THEN THE WORKED DAY WILL BY 30//7
MARCH 29 DAYS THEN THE WORKED DAY AILL BY 23    
SETMEPER 31 DAYS THEN THE WORKED DAY WILL BY 21

"""