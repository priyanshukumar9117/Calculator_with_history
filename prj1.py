#1 ->import the random module
import random

#2 ->create subjects
subjects=[
    "Shahrukh khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai cat",
    "A Group of monkeys🐒",
    "Prime minister yogi",
    "Auto Rickshaw driver from Delhi"  
]

actions=[
    "is playing cricket",
    "is singing a song",
    "is doing yoga",
    "is watching a movie",
    "is reading a book",
    "is cooking food",
    "is driving a car"
]

places_or_things=[
    "in a park",
    "at a restaurant",
    "on a beach",
    "in a library",
    "in a gym",
    "in a cinema",
    "in a kitchen",
    "on a highway"
]
print("Welcome to the Funny News Generator😹😹🙈🤩!")
while True:
    #3 ->generate a random index for each list
    subject_index=random.randint(0,len(subjects)-1)
    action_index=random.randint(0,len(actions)-1)
    place_or_thing_index=random.randint(0,len(places_or_things)-1)

    #4 ->create a sentence using the random indexes
    sentence=f'BREAKING NEWS: {subjects[subject_index]} {actions[action_index]} {places_or_things[place_or_thing_index]}'

    #5 ->print the sentence
    print(sentence,"🙈")

    #6 ->ask the user if they want to generate another sentence
    user_input=input("Do you want to generate another Funny BREAKINGNEWS? (yes/no)😃: ").strip().lower()
    if user_input not in ("yes","y"):
        break

print("Thank you for trying the funny NEWS generator!🤩")