with open("eredmenyek.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()
lines.pop(0)

hazai = 0
idegen = 0
for line in lines:
    bajnoksag = line.split(';')
    if bajnoksag[0] == 'Real Madrid':
        hazai += 1
    if bajnoksag[1] == 'Real Madrid':
        idegen += 1
print(f'3. feladat: Real Madrid: Hazai:{hazai} Idegen:{idegen}')

dontetlen = "4. feladat: Volt döntetlen? Nem"
for line in lines:
    bajnoksag = line.split(';')
    if bajnoksag[2] == bajnoksag[3]:
        dontetlen = "4. feladat: Volt döntetlen? Igen"
        break
print(dontetlen)

for line in lines:
    bajnoksag = line.split(';')
    if 'Barcelona' in line:
        print(f"5. feladat: barcelonai csapat neve: {bajnoksag[1]}")
        break

print("6. Feladat:")
teams = []
for line in lines:
    bajnoksag = line.split(';')
    if bajnoksag[5] == '2004-11-21\n':
        teams.append(f"{bajnoksag[0]}-{bajnoksag[1]} ({bajnoksag[2]}:{bajnoksag[3]})")
for team in teams:
    print(f'\t{team}')

print("7. feladat:")
stadions = dict()
for line in lines:
    bajnoksag = line.split(';')
    if bajnoksag[4] in stadions.keys():
        stadions[bajnoksag[4]] += 1
    else:
        stadions[bajnoksag[4]] = 1
for key in stadions:
    if stadions[key] > 20:
        print(f"\t{key}: {stadions[key]}")