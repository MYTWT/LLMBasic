# Tao bot tro chuyen tren telegram
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from openai import OpenAI

load_dotenv()

BOT_TOKEN = os.getenv('BOT_API_KEY')
GROQ_API_KEY =  os.getenv('GROQ_API_KEY')
client =OpenAI(
    base_url= 'https://api.groq.com/openai/v1',
    api_key= GROQ_API_KEY
)

chat_history = []

#Khoi dong khi gui lenh start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id = update.effective_chat.id, text = "Xin chào! Mình có thể giúp gì cho bạn.")

async def echo(update: Update, context : ContextTypes.DEFAULT_TYPE):
    global  chat_history
    messages = []
    for user, bot in chat_history:
        messages.append({'role' : 'user' , 'content' : user})
        messages.append({'role' : 'assistant' ,'content' : bot})
    user_message = update.message.text
    messages.append({
        'role' : 'user',
        'content' : user_message
    })

    chat_completion = client.chat.completions.create(
        messages=messages,
        model="openai/gpt-oss-120b",
    )
    bot_message = chat_completion.choices[0].message.content
    chat_history.append([user_message,bot_message])

    await context.bot.send_message(chat_id= update.effective_chat.id, text = bot_message)

#Khoi tao ung dung gan API cua bot
application = ApplicationBuilder().token(BOT_TOKEN).build()


start_handler = CommandHandler('start', start) # them chuc nang khi ta bat dau ham start
application.add_handler(start_handler)

echo_handler =  MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
application.add_handler(echo_handler)

print("Bot is running...")
application.run_polling()