# Woordenboek voor een online winkelartikel
profiel = {
    "naam": "Gaming Mouse",
    "prijs": 49.95,
    "voorraad": 100
}
print(profiel.get("naam"))
profiel["voorraad"] = 99
for key, value in profiel.items():
    print(f"De sleutel is '{key}' en waarde is '{value}'")