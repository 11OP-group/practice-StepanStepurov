#5tepa7g

log1 = set(input().split())
log2 = set(input().split())
log3 = set(input().split())

vse = log1 | log2 | log3
vezde = log1 & log2 & log3

podozritelnie = sorted(vse - vezde)

print(*podozritelnie)
