import random
list1: int = [1, 2, 3, 4, 5, 6, 7]
print(random.choice(list1))

#Creating two lists, one for first name and another for adjective
adjective_phrase = ['the rich', 'the pale', 'the agile', 'the heroic', 'the mighty', 'the brave']
first_name = ['limbaugh', 'horace', 'sinclair', 'opert' 'dunlift' 'carbigian']

#Selecting the choices for each list
something_choice = random.choice(first_name).title()
adjective_choice = random.choice(adjective_phrase).title()


#Printing the choice 
print(f'Your {adjective_choice} {something_choice}')
print("hello")