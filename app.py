from flask import Flask, request
import requests
import sqlite3
import os

app = Flask(__name__)
BOT_TOKEN = "8217755530:AAFM4hB2Ho8SzVIc2jYwR6IYTUycs4o_IuE"
ADMIN_ID = 8382061846

# دیتابیس
def init_db():
    conn = sqlite3.connect('bot_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT, first_name TEXT, last_name TEXT, phone TEXT,
            points INTEGER DEFAULT 0, referrer_id INTEGER,
            joined_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_banned BOOLEAN DEFAULT FALSE, is_verified BOOLEAN DEFAULT FALSE
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER, service_type TEXT,
            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# کیبوردها
def get_user_keyboard():
    return {
        "keyboard": [
            [{"text": "👤 حساب کاربری"}, {"text": "⚡ دریافت کانفینگ"}],
            [{"text": "⚡ دریافت DNS"}, {"text": "🐶 دریافت 1111DOGS"}],
            [{"text": "🔗 زیرمجموعه گیری"}, {"text": "📊 آمار کل ربات"}],
            [{"text": "🕵🏻 پشتیبانی"}]
        ],
        "resize_keyboard": True
    }

def get_phone_keyboard():
    return {
        "keyboard": [[{"text": "📱 ارسال شماره تلفن", "request_contact": True}]],
        "resize_keyboard": True,
        "one_time_keyboard": True
    }

# ارسال پیام
def send_message(chat_id, text, reply_markup=None):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if reply_markup:
        data["reply_markup"] = reply_markup
    try:
        requests.post(url, json=data, timeout=5)
    except:
        pass

# دستور start
def handle_start(chat_id, user_id, first_name, referrer_id=None):
    conn = sqlite3.connect('bot_data.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
    user = cursor.fetchone()
    
    if not user or not user[9]:
        send_message(chat_id, "📱 لطفاً شماره تلفن خود را برای تأیید ارسال کنید:", get_phone_keyboard())
    else:
        text = f"""👋 سلام {first_name}!
به ربات خدمات شبکه خوش آمدید!

🎯 <b>امکانات ربات:</b>
• دریافت کانفیگ V2rayNG (11 امتیاز)
• دریافت DNS (7 امتیاز) 
• دریافت 1111DOGS (2 امتیاز)
• سیستم زیرمجموعه‌گیری

از منوی زیر انتخاب کنید:"""
        send_message(chat_id, text, get_user_keyboard())
    conn.close()

# Webhook
@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json()
        
        if 'message' in data:
            message = data['message']
            chat_id = message['chat']['id']
            user_id = message['from']['id']
            first_name = message['from'].get('first_name', '')
            
            if 'text' in message:
                text = message['text']
                
                if text == '/start':
                    handle_start(chat_id, user_id, first_name)
                
                elif text == "👤 حساب کاربری":
                    send_message(chat_id, "👤 <b>حساب کاربری</b>\n\nاین بخش به زودی فعال می‌شود...")
                
                elif text == "⚡ دریافت کانفینگ":
                    send_message(chat_id, "✅ <b>سفارش ثبت شد!</b>\n\nسرویس: کانفیگ V2rayNG\nهزینه: 11 امتیاز\n\nلینک کانال: @sefaresh_shirokhorshid")
                
                elif text == "⚡ دریافت DNS":
                    send_message(chat_id, "✅ <b>سفارش ثبت شد!</b>\n\nسرویس: DNS\nهزینه: 7 امتیاز\n\nلینک کانال: @sefaresh_shirokhorshid")
                
                elif text == "🐶 دریافت 1111DOGS":
                    send_message(chat_id, "✅ <b>سفارش ثبت شد!</b>\n\nسرویس: 1111DOGS\nهزینه: 2 امتیاز\n\nلینک کانال: @sefaresh_shirokhorshid")
                
                elif text == "🔗 زیرمجموعه گیری":
                    send_message(chat_id, "🔗 <b>زیرمجموعه‌گیری</b>\n\nاین بخش به زودی فعال می‌شود...")
                
                elif text == "📊 آمار کل ربات":
                    send_message(chat_id, "📊 <b>آمار کل ربات</b>\n\nاین بخش به زودی فعال می‌شود...")
                
                elif text == "🕵🏻 پشتیبانی":
                    send_message(chat_id, "🕵🏻 <b>پشتیبانی</b>\n\nاین بخش به زودی فعال می‌شود...")
        
        return 'OK'
    except Exception as e:
        return 'ERROR', 500

@app.route('/')
def home():
    return "🤖 ربات فعال است"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
