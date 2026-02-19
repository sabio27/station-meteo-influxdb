import requests
import random
import time

# URL du serveur Flask
SERVER_URL = "http://localhost:5000/api/data"

print(" Simulateur ESP32 démarré... (Ctrl+C pour arrêter)")
print(f" Envoi vers : {SERVER_URL}\n")

while True:
    # Génération de données aléatoires
    temperature = round(random.uniform(18, 30), 2)
    humidite = round(random.uniform(30, 80), 2)

    # Données au format JSON
    data = {
        "temperature": temperature,
        "humidite": humidite
    }

    try:
        # Envoi POST vers le serveur Flask
        response = requests.post(SERVER_URL, json=data)
        
        if response.status_code == 200:
            print(f" T={temperature}°C, H={humidite}% → Envoyé avec succès")
        else:
            print(f" Erreur {response.status_code}: {response.text}")
    
    except Exception as e:
        print(f" Erreur connexion: {e}")

    time.sleep(2)  # Attendre 2 secondes