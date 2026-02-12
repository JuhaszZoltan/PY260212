class Merkozes:
  def __init__(self, sor:str):
    tmp:list[str] = sor.strip().split(';')
    self.hazai_csapat:str = tmp[0]
    self.idegen_csapat:str = tmp[1]
    self.hazai_pont:int = int(tmp[2])
    self.idegen_pont:int = int(tmp[3])
    self.helyszin:str = tmp[4]
    self.idopont:str = tmp[5]

merkozesek:list[Merkozes] = []
file = open('eredmenyek.csv', 'r', encoding='utf8')
for s in file.readlines()[1:]:
  merkozesek.append(Merkozes(s))

print(f'merkozesek szama: {len(merkozesek)} db')

rmh:int = 0
rmi:int = 0
for m in merkozesek:
  if m.hazai_csapat == 'Real Madrid': rmh += 1
  if m.idegen_csapat == 'Real Madrid': rmi += 1
print(f'real madrid hazai: {rmh}, idegen: {rmi}')

# i:int = 0
# while i < len(merkozesek) and merkozesek[i].hazai_pont != merkozesek[i].idegen_pont:
#   i += 1
# if i < len(merkozesek): print('volt dontetlen')
# else: print('nem volt dontetlen')

for m in merkozesek:
  if m.hazai_pont == m.idegen_pont:
    print('volt döntetlen')
    break
else: print('nem volt döntetlen')

# bool voltD = merkozesek.Any(x => x.HazaiPont == x.IdegenPont)
# Console.WriteLine($"{(voltD ? "" : "nem")} volt döntetlen")

for m in merkozesek:
  if 'Barcelona' in m.hazai_csapat:
    print(f'barcelonai csapat teljes neve: {m.hazai_csapat}')
    break

print('2004-11-04-i meccsek:')
for m in merkozesek:
  if m.idopont == '2004-11-21':
    print(f'\t{m.hazai_csapat} - {m.idegen_csapat} ({m.hazai_pont}:{m.idegen_pont})')

stadionok:dict[str:int] = {}

for m in merkozesek:
  if m.helyszin not in stadionok.keys():
    stadionok[f'{m.helyszin}'] = 0
  stadionok[f'{m.helyszin}'] += 1

print('azok a helyszinek, ahol tobb, mint 20 meccs volt:')
for k, v in stadionok.items():
  if v > 20: print(f'\t{k}: {v}')