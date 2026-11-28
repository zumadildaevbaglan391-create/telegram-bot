import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@ZumarkaMarket"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Сәлем! Маған тауардың суретін, бағасын, размерін жазыңыз, мен әдемілеп каналға саламын!")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text or update.message.caption or ""
    if not text:
        return
    
    lines = text.split('\n')
    title = lines[0] if lines else "Новый товар"
    
    formatted = f"🔥 {title.upper()} 🔥\n\n"
    formatted += f"{text}\n\n"
    formatted += f"📦 Заказ үшін: жекеге жазыңыз\n"
    formatted += f"🚚 Доставка бар!"
    
    try:
        if update.message.photo:
            photo_id = update.message.photo[-1].file_id
            await context.bot.send_photo(chat_id=CHANNEL, photo=photo_id, caption=formatted)
        else:
            await context.bot.send_message(chat_id=CHANNEL, text=formatted)
        await update.message.reply_text("✅ Каналға жіберілді!")
    except Exception as e:
        await update.message.reply_text(f"Қате: {e}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
