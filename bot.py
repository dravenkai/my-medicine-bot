from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ၁။ ဆေးဝါးအချက်အလက်များ
medicine_data = {
    "paracetamol": "Paracetamol: အဖျားကျ၊ ခေါင်းကိုက်၊ ကိုယ်လက်ကိုက်ခဲခြင်းအတွက် သုံးသည်။",
    "amoxicillin": "Amoxicillin: ဘက်တီးရီးယားပိုးဝင်ခြင်းကို ကုသရန် သုံးသော ပဋိဇီဝဆေးဖြစ်သည်။",
    "ibuprofen": "Ibuprofen: ရောင်ရမ်းခြင်းနှင့် နာကျင်ခြင်းကို သက်သာစေသည်။",
    "omeprazole": "Omeprazole: အစာအိမ်ရောဂါ၊ အစာအိမ်အက်စစ်ဆန်တက်ခြင်းအတွက် သုံးသည်။",
    "cetirizine": "Cetirizine: ဓာတ်မတည့်ခြင်း၊ နှာချေခြင်းအတွက် သုံးသည်။",
    "metformin": "Metformin: ဆီးချိုရောဂါအတွက် အသုံးပြုသော ဆေးဖြစ်သည်။",
    "amlodipine": "Amlodipine: သွေးတိုးရောဂါအတွက် သုံးသည်။",
    "vitamin_c": "Vitamin C: ကိုယ်ခံအားစနစ်ကောင်းမွန်စေရန် သုံးသည်။",
    "aspirin": "Aspirin: သွေးကျဲခြင်းနှင့် အကိုက်အခဲပျောက်ဆေးအဖြစ် သုံးသည်။",
    "domperidone": "Domperidone: ပျို့အန်ခြင်းကို သက်သာစေသည်။"
}

# ၂။ /start လုပ်သောအခါ Button များပြသခြင်း
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    disclaimer = "⚠️ *သတိပေးချက်*: ဤ Bot သည် အချက်အလက်ပေးရန်သာဖြစ်သည်။ ဆေးဝါးမသောက်မီ ဆရာဝန်နှင့် တိုင်ပင်ပါ။\n\nသိလိုသောဆေးကို ရွေးချယ်ပါ:"
    
    keyboard = [[InlineKeyboardButton(name.replace("_", " ").title(), callback_data=name)] for name in medicine_data.keys()]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(disclaimer, parse_mode='Markdown', reply_markup=reply_markup)

# ၃။ Button နှိပ်လိုက်သောအခါ ဆေးအချက်အလက်ထုတ်ပေးခြင်း
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    info = medicine_data.get(query.data, "အချက်အလက် မတွေ့ရှိပါ။")
    
    await query.edit_message_text(text=f"💊 *အချက်အလက်*:\n{info}\n\n/start ကိုပြန်နှိပ်ပြီး အခြားဆေးများကြည့်နိုင်ပါသည်။", parse_mode='Markdown')

if __name__ == '__main__':
    
    BOT_TOKEN = "8556446583:AAF_a79Qxnxk_g-__RmvhupDS1o5HJIDUic"
    
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    
    print("Bot is starting...")
    app.run_polling()