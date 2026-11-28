while True:
 igbo_dictionary={
"hello":"Ndewo",
"thank you":"Daalu",
"please":"Biko",
"yes":"Eeh",
"No":"Mba",
"Water":"Mmiri",
"food":"Nri",
"head":"Isi",
"house":"Ulo",
"sibling":"Nwanne",
"friend":"Enyi",
"child":"Nwa",
"sky":"Elu",
"world":"uwa",
"sun":"Anwu",
"peace":"Udo",
"mother":"Nne",
"father":"Nna",
"head":"Isi",
"hand":"Aka",

}
 word=input("Enter word:")
 if word not in igbo_dictionary:
    print ("sorry, we donot have")
 else:print(igbo_dictionary[word])


 again = input("Do you want another word? (yes/no): ")


 if again.lower() != "yes":
        print("thank you.")
        break
