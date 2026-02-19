from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from datetime import datetime
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration InfluxDB
INFLUX_URL = "http://localhost:8086"
INFLUX_TOKEN = os.getenv("INFLUX_TOKEN")  # ✅ Token depuis .env
INFLUX_ORG = "iot-org"
INFLUX_BUCKET = "station_meteo"
# ====================================================================

# Client InfluxDB
client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)
query_api = client.query_api()

# Route 1 : Recevoir les données de l'ESP32
@app.route('/api/data', methods=['POST'])
def receive_data():
    try:
        data = request.get_json()
        temperature = data.get('temperature')
        humidite = data.get('humidite')
        
        if temperature is None or humidite is None:
            return jsonify({'error': 'Données manquantes'}), 400
        
        # Écriture dans InfluxDB
        point = Point("mesures") \
            .tag("sensor", "DHT22") \
            .field("temperature", float(temperature)) \
            .field("humidite", float(humidite))
        
        write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)
        
        print(f" Données reçues : T={temperature}°C, H={humidite}%")
        return jsonify({'status': 'success'}), 200
        
    except Exception as e:
        print(f" Erreur : {e}")
        return jsonify({'error': str(e)}), 500

# Route 2 : Récupérer la dernière donnée
@app.route('/api/latest', methods=['GET'])
def get_latest():
    try:
        query = f'''
        from(bucket: "{INFLUX_BUCKET}")
          |> range(start: -1h)
          |> filter(fn: (r) => r["_measurement"] == "mesures")
          |> filter(fn: (r) => r["_field"] == "temperature" or r["_field"] == "humidite")
          |> last()
        '''
        
        result = query_api.query(org=INFLUX_ORG, query=query)
        
        data = {}
        for table in result:
            for record in table.records:
                field = record.get_field()
                value = record.get_value()
                timestamp = record.get_time()
                data[field] = value
                data['timestamp'] = timestamp.strftime('%Y-%m-%d %H:%M:%S')
        
        if data:
            return jsonify(data), 200
        else:
            return jsonify({'error': 'Aucune donnée'}), 404
            
    except Exception as e:
        print(f" Erreur : {e}")
        return jsonify({'error': str(e)}), 500

# Route 3 : Récupérer l'historique
@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        limit = request.args.get('limit', 50, type=int)
        
        query = f'''
        from(bucket: "{INFLUX_BUCKET}")
          |> range(start: -24h)
          |> filter(fn: (r) => r["_measurement"] == "mesures")
          |> filter(fn: (r) => r["_field"] == "temperature" or r["_field"] == "humidite")
          |> sort(columns: ["_time"])
          |> limit(n: {limit})
        '''
        
        result = query_api.query(org=INFLUX_ORG, query=query)
        
        # Organiser les données par timestamp
        data_dict = {}
        for table in result:
            for record in table.records:
                timestamp = record.get_time().strftime('%Y-%m-%d %H:%M:%S')
                field = record.get_field()
                value = record.get_value()
                
                if timestamp not in data_dict:
                    data_dict[timestamp] = {'timestamp': timestamp}
                data_dict[timestamp][field] = value
        
        # Convertir en liste
        data_list = list(data_dict.values())
        
        return jsonify(data_list), 200
        
    except Exception as e:
        print(f" Erreur : {e}")
        return jsonify({'error': str(e)}), 500

# Route 4 : Page d'accueil (Dashboard)
@app.route('/')
def index():
    return render_template('dashboard.html')

if __name__ == '__main__':
    print(" Serveur Flask + InfluxDB démarré sur http://localhost:5000")
    print(" Dashboard : http://localhost:5000")
    print(" API ESP32 : http://localhost:5000/api/data")
    app.run(host='0.0.0.0', port=5000, debug=True)