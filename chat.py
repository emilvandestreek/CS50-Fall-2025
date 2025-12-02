import os
from openai import OpenAI

# 1. Haal de API-sleutel op uit de omgevingsvariabelen
# Het is veiliger om je sleutel niet rechtstreeks in de code te zetten.
# Zorg ervoor dat je de omgevingsvariabele 'OPENAI_API_KEY' hebt ingesteld.
try:
    # De OpenAI client zoekt automatisch naar de OPENAI_API_KEY omgevingsvariabele
    client = OpenAI()
except Exception as e:
    print(f"Fout bij het initialiseren van de OpenAI-client: {e}")
    print("Zorg ervoor dat de 'OPENAI_API_KEY' omgevingsvariabele correct is ingesteld.")
    exit()


# 2. Definieer de prompt
vraag = "in one sentence what is CS50"
model_gebruiken = "gpt-3.5-turbo" # Een snel en kosteneffectief model


# 3. Maak de chat-voltooiingsaanvraag
try:
    response = client.chat.completions.create(
        model=model_gebruiken,
        messages=[
            {"role": "user", "content": vraag}
        ],
        max_tokens=100,  # Beperk de lengte van het antwoord
        temperature=0.7 # Geeft een gebalanceerd antwoord
    )

    # 4. Print het antwoord
    antwoord = response.choices[0].message.content
    print(f"Vraag: {vraag}")
    print("-" * 30)
    print(f"OpenAI Antwoord: {antwoord}")

except Exception as e:
    print(f"Er is een fout opgetreden tijdens de API-aanroep: {e}")
    print("Controleer je API-sleutel en internetverbinding.")