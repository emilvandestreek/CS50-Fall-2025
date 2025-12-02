def check_leeftijd(leeftijd):
    if leeftijd >17: 
        resultaat = "Volwassen"
    else: 
        resultaat = "minderjarig"
    return resultaat 

uitkomst = check_leeftijd(17.5)
print(f"Het resultaat is: {uitkomst}")
