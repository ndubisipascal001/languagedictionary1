while True:
    hausa_dictionary = {
       "hello":"sannu",
       "thank you":"na gode",
       "please":"don alaah",
       "yes":"eh",
       "no":"A'a",
       "water":"ruwa",
       "food":"abinci",
       "head":"kai",
       "house":"gida",
       "sibling":"dan'uwa",
       "friend":"aboki",
       "child":"yaro",
       "sky":"sama",
       "world":"duniya",
       "sun":"rana",
       "peace":"zaman lafiya",
       "mother":"uwa",
       "father":"aba",
       "hand":"hannu",
       }
    word=input("enter word:").lower().strip()
    if word not in hausa_dictionary:
       print("sorry,we don't have that word ") 
    else:print(hausa_dictionary[word])
    again =input("do you want another word? (yes/no): ")
    if again.lower()!="yes":
        print("thank you.")
        break

