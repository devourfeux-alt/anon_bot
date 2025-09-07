TOKEN = "8387436091:AAH-8QH_TBaxwI90gVL7GPdoS2puiqcHGLE"  # اینو با توکن واقعی خودت جایگزین کن
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! ربات آماده است.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
