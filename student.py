from course import Course

class Student:
    
    student_id = 0
    
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.courses = []
        self.student_id = Student.student_id
        Student.student_id += 1
    
    def __str__(self):
        # Calling "print(student)" from main.py will call this method instead
        # Creates a string representation of a student with first name, last name, and all courses
        student_info = f"{self.first_name} {self.last_name}: "
        for course in self.courses:
            student_info += str(course) + ", "
        return student_info.rstrip(", ")
    
    def __repr__(self):
        return self.__str__()
        
    def get_first_name(self):
        return self.first_name
        
    def get_last_name(self):
        return self.last_name
        
    def get_student_id(self):
        return self.student_id
    
    def add_course(self, new_course):
        self.courses.append(new_course)