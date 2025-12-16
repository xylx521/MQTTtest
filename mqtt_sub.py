# mqtt_sub.py
import paho.mqtt.client as mqtt

BROKER_IP = "192.168.192.8"
PORT = 1883
TOPIC = "test/azure"

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print(f"✅ 成功连接到 MQTT Broker ({BROKER_IP})")
        client.subscribe(TOPIC)
        print(f"📌 正在监听主题: {TOPIC}")
    else:
        print(f"❌ 连接失败，错误码: {rc}")

def on_message(client, userdata, msg):
    print(f"📩 收到消息 - 主题: {msg.topic} | 内容: {msg.payload.decode()}")

# 使用新版 API（推荐）或兼容旧版
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION1,  # 兼容旧写法
    # 或用新版：mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
)
client.on_connect = on_connect
client.on_message = on_message

try:
    client.connect(BROKER_IP, PORT, 60)
    client.loop_forever()
except KeyboardInterrupt:
    print("\n🛑 用户中断")
    client.disconnect()