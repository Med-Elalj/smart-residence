import json
import paho.mqtt.client as mqtt
import ssl

BROKER = "264d33b06c114433a5e2265bc838a472.s1.eu.hivemq.cloud"
PORT = 8883

client = mqtt.Client()
client.username_pw_set("mouad", "AZERazer1234")

client.tls_set(tls_version=ssl.PROTOCOL_TLS_CLIENT)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print('Connected successfully')
        client.subscribe("home/+/commands")
    else:
        print('Bad connection. Code:', rc)

    # Subscribe to ESP sensor data

def on_message(client, userdata, msg):
    print("received msg, " ,msg.topic, msg.payload)
    payload = msg.payload.decode()

    data = json.loads(payload)
    
    # 🔹 Save to database (example)
    from .models import DeviceState
    
    # Use get_or_create to avoid duplicates
    obj, created = DeviceState.objects.get_or_create(residence_id=data["residence_id"])
    setattr(obj, "led", data["led"])
    setattr(obj, "fan", data["fan"])
    setattr(obj, "window", data["window"])
    obj.save()
    print(obj,created)

client.on_connect = on_connect
client.on_message = on_message

def publish(a,b):
    client.publish(a,b)

def start():

    try:
        print(f"Broker = '{BROKER}'")
        client.connect(BROKER, PORT, 60)
        client.loop_start()
    except Exception as e:
        print("MQTT ERROR:", e)
    
def reconnect():
    print("mqtt diconnected")
    client.loop_stop()
    start()

client.on_disconnect = reconnect()