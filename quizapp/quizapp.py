# Quizapplicatie - basisversie (terminal), Mijlpaal 1
# Vragen komen uit vragen.json, scores worden bewaard in scores.json
import json
import random
import os

MAP = os.path.dirname(os.path.abspath(__file__))
VRAGEN_BESTAND = os.path.join(MAP, "vragen.json")
SCORES_BESTAND = os.path.join(MAP, "scores.json")


def laad_vragen():
    with open(VRAGEN_BESTAND, "r", encoding="utf-8") as f:
        return json.load(f)


def laad_scores():
    if not os.path.exists(SCORES_BESTAND):
        return []
    with open(SCORES_BESTAND, "r", encoding="utf-8") as f:
        return json.load(f)


def bewaar_score(naam, categorie, score, totaal):
    scores = laad_scores()
    scores.append({"naam": naam, "categorie": categorie,
                   "score": score, "totaal": totaal})
    with open(SCORES_BESTAND, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=4, ensure_ascii=False)


def kies_categorie(categorieen):
    print("\nKies een categorie:")
    for i, naam in enumerate(categorieen, start=1):
        print(f"{i}. {naam}")
    while True:
        try:
            keuze = int(input("Jouw keuze (nummer): "))
            if 1 <= keuze <= len(categorieen):
                return categorieen[keuze - 1]
            print(f"Kies een nummer tussen 1 en {len(categorieen)}.")
        except ValueError:
            print("Dat is geen getal, probeer opnieuw.")


def speel_quiz(vragen_per_categorie, naam):
    categorieen = list(vragen_per_categorie.keys())
    gekozen = kies_categorie(categorieen)
    vragen = vragen_per_categorie[gekozen][:]   # kopie van de lijst
    random.shuffle(vragen)                       # willekeurige volgorde

    score = 0
    print(f"\n--- Categorie: {gekozen} ---")
    for nummer, vraag in enumerate(vragen, start=1):
        gegeven = input(f"{nummer}. {vraag['vraag']} ")
        juist = vraag["antwoord"]
        if gegeven.strip().lower() == juist.lower():
            print("Correct!")
            score += 1
        else:
            print("Fout. Het juiste antwoord was:", juist)

    percentage = round(score / len(vragen) * 100)
    print("\n=== EINDSCHERM ===")
    print(f"Speler: {naam}")
    print(f"Categorie: {gekozen}")
    print(f"Score: {score} / {len(vragen)} ({percentage}%)")
    bewaar_score(naam, gekozen, score, len(vragen))


def toon_beste_scores():
    scores = laad_scores()
    if not scores:
        return
    print("\n=== TOP 3 ===")
    gesorteerd = sorted(scores, key=lambda s: s["score"] / s["totaal"], reverse=True)
    for s in gesorteerd[:3]:
        print(f"{s['naam']} - {s['categorie']}: {s['score']}/{s['totaal']}")


if __name__ == "__main__":
    naam = input("Wat is je naam? ").strip() or "Speler"
    speel_quiz(laad_vragen(), naam)
    toon_beste_scores()
