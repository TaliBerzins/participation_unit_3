import random


#Creating two lists, one for first name and another for adjective
adjective_phrase = ['the rich', 'the pale', 'the agile', 'the heroic', 'the mighty', 'the brave']
first_name = ['limbaugh', 'horace', 'sinclair', 'opert', 'dunlift', 'carbigian']

#Selecting the choices for each list
name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()


#Printing the choice 
print(f'Your knights name is {name_choice} {adjective_choice}')
#Last block to print it multiple times

name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()
print(f'Your knights name is {name_choice} {adjective_choice}')

name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()
print(f'Your knights name is {name_choice} {adjective_choice}')

name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()
print(f'Your knights name is {name_choice} {adjective_choice}')

name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()
print(f'Your knights name is {name_choice} {adjective_choice}')

name_choice = first_name.pop(random.randint(0,len(first_name)-1)).title()
adjective_choice = adjective_phrase.pop(random.randint(0,len(adjective_phrase)-1)).title()
print(f'Your knights name is {name_choice} {adjective_choice}')
