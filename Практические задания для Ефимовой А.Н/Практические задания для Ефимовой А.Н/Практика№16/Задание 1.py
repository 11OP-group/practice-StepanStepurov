#5tepa7g

slova = input().split()
unikalnie = sorted(set(slova))

print("Количество:", len(unikalnie))
print("Слова:", *unikalnie)
