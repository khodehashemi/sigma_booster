from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔑 اینجا توکن رباتت رو که از BotFather گرفتی بذار
TOKEN = "8481450288:AAGH9oAIDvmtVXJCssUV0jiob03BFdwza_0"

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! 🤖 من ربات تستی هستم.")

# هر پیامی که کاربر فرستاد رو برمی‌گردونه
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(update.message.text)

def main():
    app = Application.builder().token(TOKEN).build()

    # اضافه کردن هندلرها
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # اجرا
    print("ربات روشن شد ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
