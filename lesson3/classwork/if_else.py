# if statement: runs only when the condition is true
age = int(input("how old are you? "))

if age >= 18:
    print("you can vote")
    print("congratulations")

print("vote check complete")

# if/else: choose one of two paths
temp = int(input("what's the temperature outside? "))

if temp < 10:
    print("it's cold, wear a jacket")
else:
    print("no jacket needed")

print("weather check done")

# if/elif/else: handle multiple specific cases
score = int(input("whats your score out of 100? "))

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

print("grading complete")
