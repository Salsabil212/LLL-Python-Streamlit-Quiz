# Oefening 4 - Lijsten en een for-lus
vragen = ["Wat is 2 + 2?", "Wat is de hoofdstad van Frankrijk?", "Hoeveel dagen heeft een week?"]
antwoorden = ["4", "parijs", "7"]

score = 0

for i in range(len(vragen)):
    gegeven_antwoord = input(vragen[i] + " ")
    if gegeven_antwoord.lower() == antwoorden[i]:
        print("Correct!")
        score = score + 1
    else:
        print("Fout, het juiste antwoord was:", antwoorden[i])

print("Je score:", score, "/", len(vragen))