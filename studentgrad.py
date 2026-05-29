student_firstname = input("Enter you first name: ")
student_lastname = input("Enter you last name: ")
name = student_firstname + " " + student_lastname
subjects = {}
subjects["chem"] = int(input("Enter you chem marks: "))
subjects["math"] = int(input("Enter you math marks: "))
subjects["kiws"] = int(input("Enter you kiws mark: "))
subjects["phy"] = int(input("Enter you phy mark: "))
subjects["bio"] = int(input("Enter you bio mark: "))
#TO CHECK IF THE MARKS ARE MORE THAN 100 OR LESS THAN 0
#def check_grade(mark):
 #if mark > 100:
  #com= "Enter the correct marks! "
 #elif mark <= 0:
  # com = "Enetr  the correct marks!"
   #return com




#grading function
def get_grade(mark):
  if mark <=0 or mark >100:
    grade="Invalide"
    com="Enter the correct marks!"
    
  elif mark >=80:
    grade= "A"
    com="Grate work!"
  elif mark >= 75:
    grade= "A-"
    com="good work"
  elif mark >= 70:
    grade = "B+"
    com="good"
  elif mark >= 65:
    grade = "B"
    com="Good"
    
  elif mark >= 50:
    grade = "B-"
    com="Avarage"
  elif mark >= 45:
    grade = "C+"
    com="Not that good"
  elif mark >= 40:
    grade= "C-"
    com="weak"
  elif mark >= 35:
    grade=  "D+"
    com="need to put more effort"
  elif mark >= 30:
    grade= "D"
    com="poor"
  elif mark >= 25:
    grade="D-"
    com="poor"
  else:
    grade = "F"
    com="You Failled "
  return grade, com

#to find the average of the subjects
def avarage():
  #list 
  total = (
  subjects["chem"] + 
  subjects["math"] +
  subjects["kiws"] +
  subjects["phy"] +
  subjects["bio"]
  )
  
  avarage =  total /5

  #grades for each subject in which  has  a dictionari
  chem_grade, _ = get_grade(subjects["chem"])
  math_grade, _  = get_grade(subjects["math"])
  kiws_grade, _ = get_grade(subjects["kiws"])
  phy_grade, _ = get_grade(subjects["phy"])
  bio_grade, _ = get_grade(subjects["bio"])

  #the grade for the  average mark
  avg_grade, _ = get_grade(avarage)

  #loop(to find the best perfomend  subject by the student)
  best_subject = " "
  highest_mark = 0
  for subject, mark in subjects.items():
     if mark > highest_mark:
      highest_mark = mark
      best_subject = subject


 
  print(f"""
        student Name: {name}  
        Chemistry: {subjects["chem"]}  {chem_grade}
        Math: {subjects["math"]}   {math_grade}
        Kiswahili: {subjects["kiws"]} {kiws_grade}
        Physics: {subjects["phy"]} {phy_grade}
        Biology: {subjects["bio"]} {bio_grade}
      Average Mark: {avarage} {avg_grade} 
       
      The best perfomed subject is: {best_subject}: With a grade of: {highest_mark}
        """)
  
avarage()

# loops
# Lists, tuples, sets, and dictionaries