# mqtt_pub.py
import paho.mqtt.client as mqtt
import sys

BROKER_IP = "192.168.192.8"
PORT = 1883
TOPIC = "test/azure"
MESSAGE = "Hello from Python over ZeroTier!"

if len(sys.argv) > 1:
    MESSAGE = sys.argv[1]

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"✅ 连接成功，正在发布消息...")
        client.publish(TOPIC, MESSAGE)
        print(f"📤 已发布: '{MESSAGE}' 到主题 '{TOPIC}'")
        client.disconnect()
    else:
        print(f"❌ 连接失败，错误码: {rc}")

client = mqtt.Client()
client.on_connect = on_connect
client.connect(BROKER_IP, PORT, 60)
client.loop_forever()