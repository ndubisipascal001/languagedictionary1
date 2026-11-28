ogoni_language = {
    "hello":"ep-aa",
    "thank you":"mamma",
    "please":"soso",
    "yes":"yiga",
    "no":"Eeye",
    "water":"maa",
    "food":"nu-a-de",
    "head":"akobe",
    "house":"toh",
    "siblings":"woga",
    "friend":"gdo",
    "child":"nwi",
    "sky":"buyo",
    "world":"nyon-ue",
    "sun":"zii",
    "peace":"afilu",
    "mother":"ka",
    "father":"teh",
    "hand":"ba",
    "love":"wereloo",
}
word = input("find word: ").lower().strip()
if word not in ogoni_language:
    print("sorry, word not available")
else:
    print(ogoni_language[word])