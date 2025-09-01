from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import requests

# هنا حطي التوكن تاع البوت تاعك
TOKEN = "هنا_توكن_البوت"

def start(update: Update, context: CallbackContext):
    update.message.reply_text("مرحبا! أرسلي أي كلمة باش نبحثها في منصة DSpace.")

def search(update: Update, context: CallbackContext):
    query = update.message.text
    # هذا مثال بسيط، غادي نرسل الطلب للمنصة
    url = f"https://dspace.univ-ouargla.dz/rest/items?query={query}"
    try:
        response = requests.get(url)
        data = response.json()
        if len(data) == 0:
            update.message.reply_text("ما لقيتش نتائج.")
        else:
            results = ""
            for item in data[:5]:  # نجيب أول 5 نتائج فقط
                results += f"{item['name']}\n{item['link']}\n\n"
            update.message.reply_text(results)
    except:
        update.message.reply_text("وقع خطأ في البحث.")

def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, search))
    updater.start_polling()
    updater.idle()

if name == "main":
    main()
