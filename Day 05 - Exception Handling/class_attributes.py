# self.company_name -> Public attribute
# self.__company_name -> Private attribute
# self._company_name -> Protected attribute

class Company:
    def __init__(self):
        self._company_name = "Infosys"  
    
c1 = Company()
print(c1._company_name)

class B(Company):
    pass

print("Derives Class")
b1 = B()
print(b1._company_name)