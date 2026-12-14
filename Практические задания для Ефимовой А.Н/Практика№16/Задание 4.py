#5tepa7g

cia = set(input().split())
mi6 = set(input().split())
kgb = set(input().split())

dvojnie = sorted((cia & mi6) - kgb, reverse=True)

print(*dvojnie)
