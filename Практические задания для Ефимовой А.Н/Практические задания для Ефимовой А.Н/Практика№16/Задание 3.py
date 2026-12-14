# автор #5tepa7g

a = set(input().split())
b = set(input().split())

obshie = sorted(a & b)
poteryanie = sorted(a - b)

print("Общие:", *obshie)
print("Потерянные:", *poteryanie)
