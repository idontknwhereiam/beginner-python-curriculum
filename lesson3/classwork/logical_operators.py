age = int(input("how old are you? "))
has_ticket = input("do you have a movie ticket? (yes/no) ")

if age >= 13 and has_ticket == "yes":
    print("you can enter the PG-13 movie")
else:
    print("sorry, you cna't enter")

print("movie check complete")

has_pass = input("do you have a bus pass? (yes/no) ")
has_coins = input("do you have coins? (yes/no) ")

if has_pass == "yes" or has_coins == "yes":
    print("you can ride the bus")
else:
    print("you cant ride the bus")

print("bus check complete")

homework_done = input("did you do your homework (yes/no) ")

if not homework_done == "yes":
    print("go finish your homework")
else:
    print("nice job, you're all done")