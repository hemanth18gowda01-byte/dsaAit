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

    def addStudentDetails(self,name,age,USN,branch,department):
        self.name=name
        self.age=age
        self.USN=USN
        self.branch=branch
        self.department=department

    def addMarksToSubjects(self,KannadaMarks,EnglishMarks,PhysicsMarks,ChemistryMarks,MathematicsMarks):
        marks=Subjects(KannadaMarks,EnglishMarks,PhysicsMarks,ChemistryMarks,MathematicsMarks)
        marks.addTheMarksToKannada=KannadaMarks
        marks.addTheMarksToEnglish=EnglishMarks
        marks.addTheMarksToPhysics=PhysicsMarks
        marks.addTheMarksToChemistry=ChemistryMarks
        marks.addTheMarksToMathematics=MathematicsMarks