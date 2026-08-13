import sqlite3
def connect_db():
    connection = sqlite3.connect("student.db")
    return connection
    
def add_student(name , age , roll_no):
    connect = connect_db()
    cursor = connect.cursor()
    if not name.strip():
       print("Name cannot be emty")
       connect.close()
       return   
    if age <= 0:
          print("Age must be greaterthan 0")
          connect.close()
          return
          
    cursor.execute("SELECT * FROM students WHERE roll_no = ?",
    (roll_no, ))
    
    existing = cursor.fetchone()
    if existing:
       print("Roll No already existing")
       
    else:
         cursor.execute("INSERT INTO students(name ,age ,roll_no) VALUES(? ,? ,?)", 
    (name , age,roll_no))
         connect.commit()
         print("Student Added Successfully")
         connect.close()    
def view_students():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students ")
    
    students = cursor.fetchall()
    
    for student in students:
        print(
             f"ID: {student[0]} |"
             f"Name; {student[1]} |"
             f"Age: {student[2]} |"
             f"Roll_no: {student[3]}"
             )
       
    connection.close()

def select_student(name):
    connection = connect_db()
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM students WHERE name = ?",
    (name,)
    )
    
    students = cursor.fetchall()
    for student in students:
        print(student)
    connection.close()
    
def delete_student(roll_no):
    connection = connect_db()
    cursor = connection.cursor()
    
    cursor.execute("DELETE  FROM students WHERE roll_no = ?",
    (roll_no,))
    if cursor.rowcount == 0:
       print("Student not found") 
    else:
        connection.commit()
        print("Student delete successfully")
    connection.close()
    
def update_student(roll_no,name,age):
    connection = connect_db()
    cursor = connection.cursor()
    if not name.strip():
         print("name con not be emty")
         connection.close()
         return
       
    if age <= 0:
        print("Age is greaterthan 0")
        connection.close()
        return
       
    cursor.execute("UPDATE students SET name = ?, age = ? WHERE roll_no = ?", 
    (name ,age, roll_no)
    )
    if cursor.rowcount == 0:
       print("Student not found")
    else:
       connection.commit()
       print("Student updete successfully")
    
    connection.close()       
