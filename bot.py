import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

async def check_dice(update: Update, context):
    msg = update.message
    
    if msg.forward_origin:
        return
    
    if msg and msg.dice:
        if msg.dice.emoji == "🎰" and msg.dice.value == 64:
            user = msg.from_user
            username = user.username or user.first_name or "Игрок"
            
            await update.message.reply_text(
                f"🎉 У НАС ЕСТЬ ПОБЕДИТЕЛЬ! 🎉\n"
                f"Игрок @{username} выбил три семёрки 🎰!\n"
                f"🏆 Чтобы получить свой приз, срочно напиши ему:\n"
                f"@{username}\n\n"
                f"Поздравляем! 🚀"
            )

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, check_dice))
print("🎰 Бот запущен! Жду 777...")
app.run_polling()
