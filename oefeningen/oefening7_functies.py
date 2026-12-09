def begroet(naam):
    print(f"Welkom bij de quiz, {naam}!")

def bereken_percentage(score, totaal):
    percentage = score / totaal * 100
    return round(percentage, 1)

def geef_beoordeling(percentage):
    if percentage >= 80:
        return "Uitstekend"
    elif percentage >= 50:
        return "Geslaagd"
    else:
        return "Nog oefenen"

def toon_resultaat(naam, score, totaal):
    percentage = bereken_percentage(score, totaal)
    beoordeling = geef_beoordeling(percentage)
    print(f"{naam}: {score}/{totaal} ({percentage}%) - {beoordeling}")

naam = input("Wat is je naam? ")
begroet(naam)
toon_resultaat(naam, 9, 10)
toon_resultaat(naam, 6, 10)
toon_resultaat(naam, 3, 10)