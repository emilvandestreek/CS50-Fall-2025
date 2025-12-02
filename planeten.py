# Oefening: Lijsten
planeten = ["Mercurius", "Venus", "Aarde", "Mars"]
print(f"Lijst vóór append: {planeten}")

aantal = 1
while aantal < 100:
    # 1. Gebruik de append() methode (deze verandert de lijst direct)
    planeten.append("Jupiter") 

    # 2. Druk de LIJST zelf af om de wijziging te zien
    print(f"Lijst ná append: {planeten}")

    planeten.append("Yoghurt") 

    # 3. Druk de LIJST zelf af om de wijziging te zien
    print(f"Lijst ná append: {planeten}")

    # 4. Gebruik de len() functie om het nieuwe totale aantal planeten af te drukken.
    aantal = len(planeten)
    print(f"Het nieuwe totale aantal planeten is: {aantal}")