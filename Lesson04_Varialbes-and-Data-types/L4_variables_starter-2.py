# LESSON 4 STARTER CODE: VARIABLES AND DATA TYPES

# ========================================
# PART 1: Creating Variables Practice
# ========================================
name = "Pyro"
age = 15
gpa = 3.8
grade = 10

print('Student Name: ' + name)
# print("Student Age:" + age)             cannot concat
print("Student Age:", age)

# Variables can change
age = 17

# multiple assignment
subject, period = "CS100", 1

# ========================================
# PART 2: Data Types Practice
# ========================================

# four main(primitive) data types
name2 = "Pyre" # string
age = 19 # integer
gpa = 3.1 # boolean
is_present = True # boolean

# Checking data types via type function.
print(f"Name: {name}. Type: {type(name)}")
print(f"Age: {age}. Type: {type(age)}")
print(f"GPA: {gpa}. Type: {type(gpa)}")
print(f"Present: {is_present}. Type: {type(is_present)}")


# ========================================
# PART 3: Type Conversion Practice
# ========================================
grade_text = "95"
# grade_text2 = '"95"'

print(f"Original: {grade_text} {type(grade_text)}")

grade_number = int(grade_text)
print(f"As number: {grade_number} {type(grade_number)}")

gpa_number = float(gpa)
print(f"GPA: {gpa_number} {type(gpa_number)}")
gpa_text = str(gpa_number)
print(f"As string: {gpa_text} {type(gpa_text)}")

# Practice with bool() function
print(f"bool(0) - {bool(0)}") # False
print(f"bool(1) - {bool(1)}") # True
print(f"bool(10) - {bool(10)}") # True

print(f"bool('') - {bool('')}") # False
print(f"bool(' ') - {bool(' ')}") # True
print(f"bool('hi') - {bool('hi')}") # True



# ========================================
# PART 4: Variable Operations Practice  
# ========================================

color1="red"
color2="blue"
color1, color2 = color2, color1
print(f"Color2: {color2}")
print(f"Color1: {color1}")