import os
import urllib.request
import urllib.parse

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]

message = (
    "⚡️ Світло | Чайки 24\n\n"
    "🟢 Систему автоматизації запущено!\n"
    "📍 с. Чайки, вул. Валерія Лобановського, 24\n\n"
    "Це тестове повідомлення."
)

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": CHANNEL,
    "text": message
}).encode()

request = urllib.request.Request(url, data=data)

with urllib.request.urlopen(request, timeout=20) as response:
    print(response.read().decode())
    
