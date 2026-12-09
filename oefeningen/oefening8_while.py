# Oefening 8: while-loops
# 1. Aftellen
teller = 5
while teller > 0:
    print(f"Quiz start over {teller}...")
    teller = teller - 1
print("Start!")

# 2. Blijven vragen tot het antwoord juist is
antwoord = ""
pogingen = 0
while antwoord.lower() != "brussel":
    antwoord = input("Wat is de hoofdstad van België? ")
    pogingen = pogingen + 1
print(f"Juist! Je had {pogingen} poging(en) nodig.")

# 3. Doorgaan tot de gebruiker stopt
while True:
    keuze = input("Nog een vraag? (ja/nee) ")
    if keuze == "nee":
        print("Tot de volgende keer!")
        break
    print("Oké, hier komt een nieuwe vraag!")