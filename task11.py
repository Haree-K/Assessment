# The Project Estimation System

class Developer:
    def CalculateCompletionDays(self,totalwork):
        return totalwork/1.0

class SeniorDeveloper(Developer):
    def CalculateCompletionDays(self,totalwork):
        return totalwork/2.5

class  JuniorIntern(Developer):
    def CalculateCompletionDays(self,totalwork):
        return totalwork/0.5

total_work=int(input("enter work unit:"))

dev=Developer()
Seni=SeniorDeveloper()
Juni=JuniorIntern()


dev.CalculateCompletionDays(total_work)
Seni.CalculateCompletionDays(total_work)
Juni.CalculateCompletionDays(total_work)

print("Project Estimation System\n")

print("Regular Developer:", dev.CalculateCompletionDays(total_work), "days")
print("Senior Developer:", Seni.CalculateCompletionDays(total_work), "days")
print("Junior Intern:", Juni.CalculateCompletionDays(total_work), "days")