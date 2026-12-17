# Instructions

# Write a function called check_students that takes a list of students and a cohort name. 
# It should return True if every student is in the given cohort, and False if any student is not.
# Example

# check_students([
#     {"name": "Ben", "cohort": "October"},
#     {"name": "Amanda", "cohort": "April"},
#     {"name": "Matt", "cohort": "April"}
#   ], "April")
#   --> False


def check_students(students,cohort):

    for student in students:
        if student['cohort'] != cohort:
            return False
    return True

    # return print(all(student['cohort'] == cohort for i in student))




def test_check_students():
    assert check_students([
    {"name": "Ben", "cohort": "October"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}
  ], "April")  == False     

