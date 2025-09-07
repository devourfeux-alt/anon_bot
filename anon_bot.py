from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import socks
import socket

# ------------------------------
TOKEN = "8387436091:AAH-8QH_TBaxwI9OgVL7GPdoS2puiqcHGLE"  # توکن رباتت
OWNER_ID = 7065236927                                        # آی‌دی تلگرام خودت
# ------------------------------

# تنظیم پروکسی SOCKS5 (آدرس و پورت پروکسی تست‌شده)
socks.setdefaultproxy(socks.SOCKS5, "91.121.177.31", 5050)
socket.socket = socks.socksocket

# دریافت پیام از کاربران
async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    # پیام برای OWNER ارسال می‌شود
    await context.bot.send_message(
        chat_id=OWNER_ID,
        text=f"📩 پیام از {user.first_name} ({user.id}):\n{text}"
    )

    # تایید دریافت برای کاربر
    await update.message.reply_text("پیام شما ناشناس ارسال شد ✅")

# ساخت و اجرای ربات
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message))
app.run_polling()

