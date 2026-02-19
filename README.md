# 🌡️ Station Météo IoT - InfluxDB + Flask

Système de monitoring température/humidité en temps réel avec InfluxDB et Flask.

## 🚀 Fonctionnalités

- ✅ Collecte de données température/humidité
- ✅ Stockage dans InfluxDB (base de données séries temporelles)
- ✅ API REST avec Flask
- ✅ Dashboard web temps réel avec graphiques Chart.js
- ✅ Simulateur Python (en attendant ESP32 physique)

## 🛠️ Technologies utilisées

- **Backend** : Python Flask
- **Base de données** : InfluxDB 2.x
- **Frontend** : HTML5, CSS3, JavaScript, Chart.js
- **IoT** : ESP32 + DHT22 (ou simulateur Python)

## 📦 Installation

### 1. Prérequis

- Python 3.8+
- InfluxDB 2.x installé et démarré
- pip

### 2. Cloner le repository
```bash
git clone https://github.com/TON_USERNAME/station-meteo-influxdb.git
cd station-meteo-influxdb
```

### 3. Installer les dépendances
```bash
pip install flask flask-cors influxdb-client python-dotenv requests
```

### 4. Configuration InfluxDB

Créer un fichier `.env` à la racine :
```
INFLUX_TOKEN=votre_token_influxdb
```

Modifier dans `app.py` si nécessaire :
- `INFLUX_ORG` (votre organisation)
- `INFLUX_BUCKET` (votre bucket)

### 5. Lancer InfluxDB
```bash
influxd.exe
```

### 6. Démarrer le serveur Flask
```bash
python app.py
```

Le serveur démarre sur `http://localhost:5000`

### 7. Lancer le simulateur (optionnel)

Dans un autre terminal :
```bash
python simulator.py
```

## 📊 Accès au Dashboard

Ouvrez votre navigateur : `http://localhost:5000`

## 📁 Structure du projet
```
station_meteo_influx/
├── app.py              # Serveur Flask + API
├── simulator.py        # Simulateur ESP32
├── .env               # Variables d'environnement (non versionné)
├── .gitignore
├── README.md
└── templates/
    └── dashboard.html  # Interface web
```

## 🔧 Configuration ESP32 (matériel physique)

*À venir quand le matériel sera disponible*

## 📈 Améliorations futures

- [ ] Code Arduino pour ESP32 réel
- [ ] Alertes email/SMS
- [ ] Export CSV
- [ ] Intégration Grafana
- [ ] Authentification utilisateur
- [ ] Déploiement cloud

## 📝 Licence

MIT

## 👤 Auteur

Votre Nom - TP IoT Master 2