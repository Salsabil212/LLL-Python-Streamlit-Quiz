# Oefening 10: strings bewerken
antwoord = "  Brussel  "
print(f"[{antwoord.strip()}]")      # spaties weg
print(antwoord.strip().lower())     # kleine letters
print(antwoord.strip().upper())     # hoofdletters

vraag = "Wat is de hoofdstad van België?"
print(len(vraag))                   # aantal tekens
print(vraag.split())                # lijst van woorden
print("hoofdstad" in vraag)         # True of False
print(vraag.replace("België", "Frankrijk"))

def is_juist(invoer, correct):
    return invoer.strip().lower() == correct.lower()

print(is_juist("  BRUSSEL ", "Brussel"))   # True
print(is_juist("Antwerpen", "Brussel"))    # False
