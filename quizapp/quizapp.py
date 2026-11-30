# Quizapplicatie - basisversie (terminal), Mijlpaal 1
# Vragen komen uit vragen.json zodat ze aanpasbaar zijn zonder code te herschrijven
import json

def laad_vragen(bestand="vragen.json"):
    with open(bestand, "r", encoding="utf-8") as f:
        return json.load(f)

def kies_categorie(categorieen):
    print("\nKies een categorie:")
    for i, naam in enumerate(categorieen, start=1):
        print(f"{i}. {naam}")
    keuze = input("Jouw keuze (nummer): ")
    try:
        index = int(keuze) - 1
        return categorieen[index]
    except (ValueError, IndexError):
        print("Ongeldige keuze, ik kies de eerste categorie.")
        return categorieen[0]

def speel_quiz(vragen_per_categorie):
    categorieen = list(vragen_per_categorie.keys())
    gekozen = kies_categorie(categorieen)
    vragen = vragen_per_categorie[gekozen]

    score = 0
    print(f"\n--- Categorie: {gekozen} ---")
    for vraag in vragen:
        gegeven = input(vraag["vraag"] + " ")
        juist = vraag["antwoord"]
        if gegeven.strip().lower() == juist:
            print("Correct!")
            score += 1
        else:
            print("Fout. Het juiste antwoord was:", juist)

    print("\n=== EINDSCHERM ===")
    print(f"Categorie: {gekozen}")
    print(f"Score: {score} / {len(vragen)}")
    percentage = round((score / len(vragen)) * 100)
    print(f"Percentage: {percentage}%")

if __name__ == "__main__":
    vragen_data = laad_vragen()
    speel_quiz(vragen_data)
