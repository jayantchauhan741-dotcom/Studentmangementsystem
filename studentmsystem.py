class student:
    def __init__(self ,student_id, name, age , marks): #constrructor
      self.student_id = student_id
      self.name = name
      self.age = age
      self.marks = marks

    def display(self): #obbject method to ispaly studentdata 
       print("\nstudent ID :",self.student_id)
       print("name         :", self.name)  
       print("Age           :",self.age)
       print("Mark          :",self.marks)

class studentmanagementSystem:
   def __init__(self):
     self.students =[]     #empty list   

   def add_students(self):
      student_id = int(input("enter student ID : "))
      name = input("Enter student name :")
      age = int(input("enter the age : "))
      marks = float(input( "enter the marks :"))  
     
      new_student = student(student_id,name ,age,marks)
      self.students.append(new_student)
      
      print("student added successfully!")
    
   def view_students(self):
      if len(self.students) == 0:
         print("No student found!") 
      else:
         for i in    self.students:
            i.display()
   
   def search_student(self): 
      student_id = int(input("Enter student id to search :"))

      for i in self.students:    
         if i.student_id == student_id:
            print("student Found!")
            i.display()
            return
         print("student not found ")   

   def update_makrks(self):
      student_id = int(input("enter student id :")) 

      for i in self.students:
         if i.studetn_id == student_id:
             new_marks = float(input(" enter new marks :"))
             i.marks = new_marks
             print(" marks updated success fully !")
             return 
         print("studetn not found")

   def delete_student(self):
      student_id = int(input(" enter student id : "))     
      
      for i in self.students:
         if i.student_id == student_id:
            self.students.remove(i)
            print("student   deleted successfully :")  
            return
         print("student not found!")

   def display_topper(self):
      if len(self.student) == 0:
         print("no student available!") 
      else:
         topper = self.student[0]

         for i in self.students: 
          if i.marks > topper.marks:
             topper = i
          print("\n topper details")
          topper.display()

sms = studentmanagementSystem()

while True:
   
   print("\n=====STUDENT MANGEMENT SYSTEM=====")
   print("1. add student")
   print("2. View student")
   print("3. search student")
   print("4. update marks ")
   print("5. delete student")
   print("6. display topper")
   print("7. exit")


   choice = int(input(" enter your choice : "))
   
   if choice == 1:
      sms.add_students()
      
   elif  choice == 2: 
      sms.view_students()

   elif choice == 3 :   
      sms.search_student()


   elif choice == 4 : 
    sms.update_makrks()

      
   elif choice == 5 :   
      sms.delete_student()

   elif choice == 6 :   
      sms.display_topper()

   elif choice == 7 : 
      print("Thank You")
      break
   else:
      print("invalid choice! ")