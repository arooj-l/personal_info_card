# 1 Welcome massage
"""
    ###############################
          Personal Info Card
    ###############################
"""
print("""
    ###############################
          Personal Info Card
    ###############################
""")
# 2 Collect / Format Personal Info
name =     input("Enter your name: ")
age  =     int(input("Enter your age: "))
city =     input("Enter your city: ")
hobbies =  input("Enter your hobbies: ")
goals =    input("Enter your goals: ")

# 3 Process data
if age < 18:
    status = "minor"
else:
    status = "adult"

# 4 Display info card
print("""
    ###############################
          Personal Info Card
    ###############################
""")

print(f"name : {name}")
print(f"age :  {age} ({status})")
print(f"city : {city}")
print(f"hobbies : {hobbies}")
print(f"goals : {goals}")