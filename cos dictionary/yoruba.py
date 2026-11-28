yoruba_language = {
    "hello": "Bawo",
    "thank you": "E se",
    "please": "Jowo",
    "yes": "Beeni",
    "no": "Rara",
    "water": "Omi",
    "food": "Ounje",
    "head": "Ori",
    "house": "Ile",
    "sibling": "Omo iya",
    "friend": "Ore",
    "child": "Omo",
    "sky": "Orun",
    "world": "Aye",
    "sun": "Oorun",
    "peace": "Alafia",
    "mother": "Iya",
    "father": "Baba",
    "hand": "Owo",
    "love": "Ife",
}

while True:
    word = input("Find word: ").lower().strip()


    if word in yoruba_language:
        print(yoruba_language[word])
    else:
        print("Sorry, word not available")

    choice = input("Do you want to continue? (yes/no): ").lower().strip()
    if choice == "no":
        print("Goodbye!")
        break