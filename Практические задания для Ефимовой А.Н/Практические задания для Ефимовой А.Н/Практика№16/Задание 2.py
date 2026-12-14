#5tepa7g

baza = set(input().split())
novie = input().split()

for id_chel in novie:
    if id_chel not in baza:
        baza.add(id_chel)
        print("ADDED")
    else:
        print("OK")
