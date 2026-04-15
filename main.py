from course import Course
from student import Student

math = Course("Algebra I")
language = Course("Spanish I")
science = Course("Earth Science")
history = Course("U.S. History I")
phys_ed = Course("Physical Education I")

art = Course("Visual Arts")
music = Course("Music")

test_student = Student("Jill", "Sample")
test_student.add_course(math)
test_student.add_course(language)
test_student.add_course(science)
test_student.add_course(history)

test_student2 = Student("Bill", "Sample")
test_student2.add_course(math)
test_student2.add_course(phys_ed)
test_student2.add_course(science)
test_student2.add_course(history)

test_student3 = Student("Anderdingus", "Sample")
test_student3.add_course(math)
test_student3.add_course(history)
test_student3.add_course(science)
test_student3.add_course(phys_ed)

student_list = [test_student, test_student2, test_student3]

print(student_list)

for student in student_list:
    print(student)