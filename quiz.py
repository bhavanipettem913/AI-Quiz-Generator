print("Welcome to AI Quiz Generator")

score = 0

# Question 1
answer = input("What is Python? ")

if answer == "programming language":
    
    print("Correct")
    score = score + 1

else:
    print("Wrong")

# Question 2
answer = input("What is AI? ")

if answer == "artificial intelligence":
    
    print("Correct")
    score = score + 1

else:
    print("Wrong")

print("Final Score:", score)

file = open("scores.txt", "a")

file.write("Score: " + str(score) + "\n")

file.close()