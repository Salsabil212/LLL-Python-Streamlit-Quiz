# Oefening 6 - Lijst van dictionaries - dit lijkt al sterk op een echte quizvragenbank
quizvragen = [
    {"categorie": "Wiskunde", "tekst": "Wat is 7 + 8?", "antwoord": "15"},
    {"categorie": "Geschiedenis", "tekst": "In welk jaar eindigde WOII?", "antwoord": "1945"},
    {"categorie": "Aardrijkskunde", "tekst": "Wat is de hoofdstad van Spanje?", "antwoord": "madrid"},
]

score = 0
for vraag in quizvragen:
    print("\n[" + vraag["categorie"] + "]")
    gegeven = input(vraag["tekst"] + " ")
    if gegeven.lower().strip() == vraag["antwoord"]:
        print("Correct!")
        score += 1
    else:
        print("Fout. Juiste antwoord:", vraag["antwoord"])

print("\nEindscore:", score, "/", len(quizvragen))
