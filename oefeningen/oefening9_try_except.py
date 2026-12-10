# Oefening 9: foutafhandeling met try/except
def vraag_getal(vraag):
    while True:
        try:
            return int(input(vraag))
        except ValueError:
            print("Dat is geen getal, probeer opnieuw.")

def vraag_keuze(vraag, minimum, maximum):
    while True:
        getal = vraag_getal(vraag)
        if minimum <= getal <= maximum:
            return getal
        print(f"Kies een getal tussen {minimum} en {maximum}.")

leeftijd = vraag_getal("Hoe oud ben je? ")
print(f"Je bent {leeftijd} jaar.")

print("Wat is 3 + 4?")
print("1) 6   2) 7   3) 8")
keuze = vraag_keuze("Jouw antwoord (1-3): ", 1, 3)
if keuze == 2:
    print("Juist!")
else:
    print("Fout, het was 7.")

try:
    print(10 / 0)
except ZeroDivisionError:
    print("Je kunt niet delen door 0!")