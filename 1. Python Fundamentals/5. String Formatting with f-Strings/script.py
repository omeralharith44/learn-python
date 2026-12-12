name = "Treasure"
color = "blue"
restaurant = "Beau Thai"

about_me = f"My name is {name}, my favorite color is {color}, and my favorite place to eat is {restaurant}."

print(about_me)

# Challenge: Excuse Generator

# Don't feel like going out tonight? Write a program that generates excuses for why you have to stay in.

# 1. Define these variables: first_name, event, number, noun, and verb. Use whatever values you want, as long as they match the format. 
# 2. Write an f-string using your variables that generates a one-sentence excuse. Here's an example of what your output should look like: 
#    "Sorry [Ted], I can't go to [the movies] — I have [345] [bees] to [crochet] and honestly it's taking longer than expected."
# 3. Print it! Change some or all of the values to create a new excuse. Print again. 
first_name = "omer"
event = "the concert"
number = 3432
noun = "sauce pans"
verb = "scrub"
# f in string formatting allows you to embed expressions inside string literals, using curly braces {}. This makes it easy to create dynamic strings that can include variable values or even expressions.
sentence = f"Sorry {first_name}, I can't go to {event} — I have {number} {noun} to {verb} and honestly it's taking longer than expected."
print(sentence)