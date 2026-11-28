while True:
    tarok_dictionary = {
        "hello": "O wong sang ya",
        "thank you": "Dingchinani",
        "please": "Kusuk",
        "yes": "Ee",
        "no": "Kat",
        "water": "Ndang",
        "food": "Izan",
        "head": "Ishi",
        "house": "Alep",
        "sibling": "Owan",
        "friend": "Ogenang",
        "child": "Uyen",
        "sky": "Isal",
        "world": "Iduniya",
        "sun": "Iyi",
        "peace": "Nlem",
        "mother": "Unang",
        "father": "Upon",
        "hand": "Awo",
    }

    word = input("Enter word:").lower()
    if word in tarok_dictionary:
        print(tarok_dictionary[word])
    else:
        print("Word not found")