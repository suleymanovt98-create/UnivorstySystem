from person import Person

class Student(Person):
    studentCount = 0



    def __init__(self, name, surname, age, studentID, scholarship):
        super().__init__(name, surname,age)
        self.studentID =studentID
        self.scholarship =scholarship

        Student.studentCount += 1


    def addGrade(self,grade):
        if 0<= grade <100:
            self.grades.append(grade)
        else:
            print("grade must to betwen 0 and 100")


    @property
    def grades(self):
        return self.__grades.copy()



    def getAvirage(self):
        if len(self.__grades) == 0:
            return 0

        return sum(self.__grades)/ len(self.__grdes)



    def __str__(self):
        return f"ID:{self.studentID}{super{}.__str__()}
        
        
    @classmethod
    def getStudentCount(cls):
        
        return cls.studentCount
