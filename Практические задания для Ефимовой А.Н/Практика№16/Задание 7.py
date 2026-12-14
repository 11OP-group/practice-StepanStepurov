#5tepa7g

otdel1 = set(map(int, input().split()))
otdel2 = set(map(int, input().split()))
otdel3 = set(map(int, input().split()))

vse_id = set(range(11))
prishli = otdel1 | otdel2 | otdel3

prizraki = sorted(vse_id - prishli)

print(*prizraki)
