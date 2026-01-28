import random


sonad = ["juust", "ratas", "kalad", "mõnus", "parim", "sõber", "õhuke", "õunad", "päike", "beebi"]

sonad = [w for w in sonad if len(w) == 5]


suvaline = random.choice(sonad)


voimalused = 6
pikkus = len(suvaline)
print(f"Tere tulemast Wordle-stiilis mängu! Arva {pikkus}-täheline sõna.")
print("-" * pikkus)

attempt = 0
while attempt < voimalused:
    guess = input(f"Katse {attempt + 1}/{voimalused}: ").lower()

    if len(guess) != pikkus:
        print(f"Palun sisesta täpselt {pikkus}-täheline sõna.")
        continue

    vastus = ""
    for i in range(pikkus):
        if guess[i] == suvaline[i]:
            vastus += "*"  
        elif guess[i] in suvaline:
            vastus += "~"  
        else:
            vastus += guess[i]  

    print("Tagasiside:", vastus)

    if guess == suvaline:
        print(f"Palju õnne! Arvasid sõna õigesti: {suvaline}")
        break

    attempt += 1

if guess != suvaline:
    print(f"Kahjuks ei õnnestunud. Õige sõna oli: {suvaline}")
