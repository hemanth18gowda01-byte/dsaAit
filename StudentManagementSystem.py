class Subjects:
    def __init__(self,Kannada:int,English:int,Physics:int,Chemistry:int,Mathematics:int):
        self.Kannada=Kannada
        self.English=English
        self.Physics=Physics
        self.Chemistry=Chemistry
        self.Mathematics=Mathematics
        

    def addTheMarksToKannada(self,marks:int):
        self.Kannada=marks
    def addTheMarksToEnglish(self,marks:int):
        self.English=marks
    def addTheMarksToPhysics(self,marks:int):
        self.Physics=marks
    def addTheMarksToChemistry(self,marks:int):
        self.Chemistry=marks
    def addTheMarksToMathematics(self,marks:int):
        self.Mathematics=marks
    
    


class Student:
    def __init__(self,name:str,age:int,USN:str,branch:str,department:str):
        self.name=name
        self.age=age
        self.USN=USN
        self.branch=branch
        self.department=department
        self.subjects=Subjects(0,0,0,0,0)

    def addStudentDetails(self,name,age,USN,branch,department,subjects):
        self.name=name
        self.age=age
        self.USN=USN
        self.branch=branch
        self.department=department
        self.subjects=subjects

    def getStudentDetails(self):
        return f"Name: {self.name}, Age: {self.age}, USN: {self.USN}, Branch: {self.branch}, Department: {self.department}, Subjects: Kannada-{self.subjects.Kannada}, English-{self.subjects.English}, Physics-{self.subjects.Physics}, Chemistry-{self.subjects.Chemistry}, Mathematics-{self.subjects.Mathematics}"

    def removeStudentDetails(self):
        self.name=None
        self.age=None
        self.USN=None
        self.branch=None
        self.department=None
        self.subjects=None

    def updateStudentDetails(self,name,age,USN,branch,department):
        self.name=name
        self.age=age
        self.USN=USN
        self.branch=branch
        self.department=department
        self.subjects=Subjects(0,0,0,0,0)