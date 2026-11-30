# Oefening 5 - Dictionaries (sleutel-waarde) - basis voor quizvragen met categorie
vraag = {
    "categorie": "Wiskunde",
    "tekst": "Wat is 5 keer 6?",
    "antwoord": "30",
    "moeilijkheid": "makkelijk"
}

print("Categorie:", vraag["categorie"])
print("Vraag:", vraag["tekst"])

gegeven = input("Jouw antwoord: ")
if gegeven == vraag["antwoord"]:
    print("Correct!")
else:
    print("Fout. Het juiste antwoord was:", vraag["antwoord"])
