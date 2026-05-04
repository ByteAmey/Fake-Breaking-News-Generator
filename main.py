import random

subjects = {
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
}

actions = {
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
}

places_or_things = {
    "at Red Fort",
    "in Mumbai Local Train",
    "a place of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate"
}

while True:
    subject = random.choice(list(subjects))
    action = random.choice(list(actions))
    place_or_thing = random.choice(list(places_or_things))

    headline = f"Breaking News: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

print("\n Thanks for using the Fake News Headline Generator. Have a fun day")