"""
Autors: Nora Bembere
Datums: 02.12.2026
Mērķis: Aprēķināt varoņa punktus duelī.
"""
vards = input("Ievadi varoņa vārdu: ")
speks = int(input("Uzbrukuma spēks: "))
veiksme = float(input("Veiksmes koeficients: "))

rezultats = speks ** 2 + veiksme * 3
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
