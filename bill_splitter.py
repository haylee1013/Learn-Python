print("Welcome to the Bill Splitter!") # show a message on the screen
bill = float(input("Enter the bill total (RM): ")) # ask, then turn the answer into a number
print("You typed:", bill) # show what was on the screen
print("Bill plus RM10 tip:", bill + 10) # prove it is a number by doing maths
people = int(input("How many people? ")) #people as a whole number
share = bill / people # divide the bill equally
print(f"Each person pays RM{share:.2f}") # show the share with 2 demcimal places