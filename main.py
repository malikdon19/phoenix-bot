import requests, time, re, hashlib
from threading import Timer

TELEGRAM_BOT_TOKEN = "8884588281:AAFne5qaYXpOdhUbQMSl_tHQPfMLM7Q-Cgk"
TELEGRAM_GROUP_ID = "-1003378136269"
CR_API_URL = "http://147.135.212.197/crapi/st/viewstats"
CR_API_TOKEN = "RVVQSkVBUzRgbpBXZoaJe3OGiYlVT098VG-RfX93b0Z7ZGKCQlJSiw=="

ADMIN_ID_LINK = "https://t.me/broken_146" 
NUMBER_CHANNEL_URL = "https://t.me/kabeernunberzone973"
WHATSAPP_GROUP_URL = "https://chat.whatsapp.com/KXqCQn4Q9fLETLe3wxT3o6"

sent_cache = set()

def extract_otp(text):
    m = re.search(r"\b(\d{3})[- ]?(\d{3,5})\b", text)
    if m: return f"{m.group(1)}{m.group(2)}" if len(m.groups()) > 1 else m.group(1)
    fallback = re.findall(r'\d{4,8}', text)
    return fallback[0] if fallback else "XXXXXX"

def send_nexa(sender, number, otp):
    text = f"<b>NEXA PHOENIX ZONE 🐦‍🔥</b>\n\n<code>╭━━━━━━━━━━━━━━━━━━━━╮\n┃ 📩 {sender} ┊ 🌍 {number[:3]}phoenix{number[-3:]}\n╰━━━━━━━━━━━━━━━━━━━━╯</code>\n\n⚡️ <code>{otp}</code>\n\n👤 <b>Owner:</b> Kabeer Malik"
    payload = {
        "chat_id": TELEGRAM_GROUP_ID, "text": text, "parse_mode": "HTML", "disable_web_page_preview": True,
        "reply_markup": {"inline_keyboard": [[{"text": "📱 Number Channel", "url": NUMBER_CHANNEL_URL}],[{"text": "Owner 👤", "url": ADMIN_ID_LINK}, {"text": "🟢 WhatsApp", "url": WHATSAPP_GROUP_URL}]]}
    }
    try:
        r = requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage", json=payload, timeout=15)
        if r.status_code == 200:
            msg_id = r.json()["result"]["message_id"]
            Timer(120, lambda: requests.post(f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/deleteMessage", json={"chat_id": TELEGRAM_GROUP_ID, "message_id": msg_id}, timeout=10)).start()
    except Exception as e: print(e)

print(">>> NEXA PHOENIX SYSTEM LIVE")
while True:
    try:
        r = requests.get(f"{CR_API_URL}?token={CR_API_TOKEN}&records=10", timeout=15)
        if r.status_code == 200:
            for sms in reversed(r.json()):
                sender, number, message = str(sms[0]), str(sms[1]), str(sms[2])
                sms_hash = hashlib.md5(f"{number}{message}".encode()).hexdigest()
                if sms_hash not in sent_cache:
                    sent_cache.add(sms_hash)
                    send_nexa(sender, number, extract_otp(message))
        time.sleep(8)
    except: time.sleep(10)
