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
        return (
            f" Name: {self.name} \n Age: {self.age} \n USN: {self.USN} \n "
            f"Branch: {self.branch} \n Department: {self.department} \n "
            "____________________________________________________________\n"
            f" Subjects:\n Kannada-{self.subjects.Kannada} \n "
            f"English-{self.subjects.English} \n Physics-{self.subjects.Physics} \n "
            f"Chemistry-{self.subjects.Chemistry} \n "
            f"Mathematics-{self.subjects.Mathematics}"
        )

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

if __name__=="__main__":
    student1=Student("Dhanush",19,"USN001","ECE","Engineering")
    student1.subjects.addTheMarksToKannada(85)
    student1.subjects.addTheMarksToEnglish(90)
    student1.subjects.addTheMarksToPhysics(95)
    student1.subjects.addTheMarksToChemistry(80)
    student1.subjects.addTheMarksToMathematics(88)

    print(student1.getStudentDetails())