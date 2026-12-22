import csv

 # Function to handle adding a student

def create_student(student_name, student_id):
    '''Return a student record as a dictionary with the given name and ID.'''
    student = {
        "name": student_name,
        "id": student_id,
    }
    return student


def save_student(student):
    '''Save a student record to a CSV file.'''
    with open('students.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([student['name'], student['id']])

def check_login(username, password):
    '''Check if the provided username and password are valid.'''
    if username == "admin" and password == "password123":
        return True
    else:
        return False