from database import (
            add_student,
            view_students,
            select_student,
            delete_student,
            update_student
     )
while True:
      print("=====Student Management System =====")
      print("1.Add Student")
      print("2.View Student")
      print("3.Select student")
      print("4.Delete Student")
      print("5.Update student")
      print("6.Exit")
      
      choice = input("Enter choice:")
      
      if choice == "1":
          
          try:
             name = input("Enter new student name :")
             age =int( input("Enter new student age:"))
             roll_no = int(input("Enter new Student roll no:"))
             add_student(name,age,roll_no)
             
             print ("Student added Successfully")
          except ValueError:
             print("Age and Roll No must be numbers")
      
      
      elif choice == "2":
           view_students()
      
      elif choice == "3":
           name = input("Enter Select name :")
           select_student(name)
      
      elif choice == "4":
           try:
              roll_no =int(input("Enter delete roll_no :"))
                                                                    
              confirm =input("Are you sure (y/n):").lower()             
              if confirm == "y":
                   delete_student(roll_no)
              else:
                   print("Delete cancel")
           except ValueError:
                   print("Roll No must be a number")
                   
      
      elif choice =="5":
            try:
                roll_no = int(input("Enter roll no:"))
                name = input("Enter name for Update:")
                age = int(input("Enter age for update:"))
                update_student(roll_no,name, age)
            except ValueError:
                print("Rool NO and age must be numbers")
     
      elif choice == "6":
           print("Thank you")
           
      else:
           print("invalide choice")
