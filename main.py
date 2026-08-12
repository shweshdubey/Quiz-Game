print("Hey, Welcome to my quiz game!!!")

playing = input("Do you really want to play this??? ")

if playing.lower() != "yes":
    quit()

print("Okay! Let's Have Some Serious Questions For The Sake Of Humanity :)")
score = 0

#----------------------Questions----------------------#

answer = input("1. What does CPU stand for? ")

if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
    

answer = input("2. What does RAM stand for? ")

if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("3. What does GPU stand for? ")

if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("4. What does HTML stand for? ")

if answer.lower() == "hypertext markup language":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("5. What does URL stand for? ")

if answer.lower() == "uniform resource locator":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("6. What does HTTP stand for? ")

if answer.lower() == "hypertext transfer protocol":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("7. What does USB stand for? ")

if answer.lower() == "universal serial bus":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("8. What does AI stand for? ")

if answer.lower() == "artificial intelligence":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("9. What does SQL stand for? ")

if answer.lower() == "structured query language":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


answer = input("10. What does OS stand for? ")

if answer.lower() == "operating system":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

#----------------------------Results--------------------------#

print("You Got " + str(score) + "/10 Questions Correct!!!" )
print("That's Make You " + str((score / 10) * 100) + "% Correct In This Quiz")
