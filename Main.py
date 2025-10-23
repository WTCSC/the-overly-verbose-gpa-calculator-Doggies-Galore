#Init
print("Welcome to the GPA Calculator!"
      "\nThis program will help you calculate your GPA based on your course grades.")
#Input
num_courses = 0
while True:
    try:
        num_input = input("Enter the number of courses you are taking: ").strip()
        num_courses = int(num_input)
        if num_courses <= 0:
            print("Please enter an integer greater than 0.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter a whole number (e.g. 3).")
total_points = 0
#Initialize grade list
grades= []
#Loop through each course to get grades
for i in range(num_courses):
    grade = float(input(f"Enter the grade for course {i + 1} (0-100): "))
    while grade < 0 or grade > 100:
        print("Invalid grade. Please enter a value between 0 and 100.")
        grade = float(input(f"Enter the grade for course {i + 1} (0-100): "))
    grades.append(grade)
#Function to convert percentage to GPA points
def grade_to_gpa(grade):
    if grade >= 90:
        return 4.0
    elif grade >= 80:
        return 3.0
    elif grade >= 70:
        return 2.0
    elif grade >= 60:
        return 1.0
    else:
        return 0.0
#Calculate total GPA points
for grade in grades:
    total_points += grade_to_gpa(grade)
#Calculate GPA
gpa = total_points / num_courses
#Output
print(f"Your GPA is: {gpa:.2f}")
#UX - Breakdown by semester
slice = input("Would you like to see a breakdown by semester? (yes/no): ").strip().lower()
if slice == 'yes':
    sem_gpas = []
    semesters = int(input("Enter the number of semesters: "))
    for s in range(semesters):
        sem_courses = int(input(f"Enter the number of courses for semester {s + 1}: "))
        sem_total_points = 0
        for c in range(sem_courses):
            sem_grade = float(input(f"Enter the grade for course {c + 1} in semester {s + 1} (0-100): "))
            sem_total_points += grade_to_gpa(sem_grade)
        sem_gpa = sem_total_points / sem_courses
        print(f"GPA for semester {s + 1} is: {sem_gpa:.2f}")
        print("-----------------------------")
        sem_gpas.append(sem_gpa)
    overall_gpa = sum(sem_gpas) / semesters
    # Semester Insights
    if len(sem_gpas) >= 2:
      if sem_gpas[0] > overall_gpa:
            print("It looks like you fell off after your first semester. Womp womp.")
      elif sem_gpas[-1] > overall_gpa:
            print("Great job finishing strong in your last semester!")
      else:
            print("Your performance has been consistent across semesters.")
      print(f"Overall GPA across all semesters is: {overall_gpa:.2f}")

#UX - GPA Goal Setting
goal=input("Would you like to set a GPA goal? (yes/no): ").strip().lower()
if goal == 'yes':
    target_gpa = float(input("Enter your target GPA (0.0 - 4.0): "))
    if target_gpa < 0.0 or target_gpa > 4.0:
        print("Invalid GPA target. Please enter a value between 0.0 and 4.0.")
    elif gpa >= target_gpa:
        print(f"Congratulations! You have already achieved your target GPA of {target_gpa:.2f}.")
    else:
      #Find if it could be achieved by increasing one course grade to a 4.0
      achievable = False
      for i in range(num_courses):
            current_gpa_points = total_points - grade_to_gpa(grades[i]) + 4.0
            new_gpa = current_gpa_points / num_courses
            if new_gpa >= target_gpa:
                  achievable = True
                  break
      if achievable:
            print(f"You can achieve your target GPA of {target_gpa:.2f} by improving one of your course grades to an A (4.0).")
            print(f"Consider improving the grade for course {i + 1}.")
      else:
            print(f"Unfortunately, achieving a GPA of {target_gpa:.2f} is not possible by improving just one course grade.")
