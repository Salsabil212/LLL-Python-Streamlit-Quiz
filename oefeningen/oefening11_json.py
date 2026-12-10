# Oefening 11: JSON lezen en schrijven
import json

speler = {"naam": "Salsabil", "score": 7, "totaal": 10}
print(speler) 	
with open("oefeningen/speler.json", "w", encoding="utf-8") as bestand:
    json.dump(speler, bestand, indent=4)

print("Opgeslagen in speler.json!")
with open("oefeningen/speler.json", "r", encoding="utf-8") as bestand:
    geladen = json.load(bestand)

percentage = geladen["score"] / geladen["totaal"] * 100
print(f"{geladen['naam']} haalde {percentage}%")