import random

subjects = [
    "Shah Rukh Khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai cat",
    "Prime Minister Modi",
    "An auto rickshaw driver from Delhi"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]

places_or_things = [
    "at Red Fort",
    "in a Mumbai local train",
    "a plate of samosas",
    "inside Parliament",
    "at Ganga Ghat",
    "during an IPL match",
    "at India Gate"
]

# Start the headline generator loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        print("\nThanks for using the Fake News Headline Generator. Have a fun day!")
        break
