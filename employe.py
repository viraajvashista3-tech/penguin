class person:
    def __init__(self,id,name):
        self.id = id
        self.name = name
    
    def display(self):
        print("The id of this person is:",self.id,". The name of this person is:",self.name)
class employee(person):
    def __init__(self,id,name,salary,post):
        self.salary = salary
        self.post = post
        person.__init__(self,id,name)
objec = employee(15234,"Hi","£41234","manager")
objec.display()