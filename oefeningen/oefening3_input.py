# Oefening 3 - Input van de gebruiker
naam = input("Wat is je naam? ")
antwoord = input("Wat is de hoofdstad van België? ")

if antwoord.lower() == "brussel":
    print(naam, ", dat is correct! Brussel is de hoofdstad.")
else:
    print(naam, ", helaas, het juiste antwoord was Brussel.")