import os
from dotenv import load_dotenv
from zalo_bot import Update
from zalo_bot.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from openai import OpenAI

load_dotenv()

BOT_TOKEN = os.getenv('ZALO_BOT_API_KEY')
GROQ_API_KEY =  os.getenv('GROQ_API_KEY')
client =OpenAI(
    base_url= 'https://api.groq.com/openai/v1',
    api_key= GROQ_API_KEY
)

chat_history = []

#Khoi dong khi gui lenh start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id = update.message.chat.id, text = "Xin chào! Mình có thể giúp gì cho bạn.")

async def send_long_message(update, context, text): # zalo gioi han dau ra tin nhan 1 lan nho hon 2000 ki tu vi vay phai chia nho ra
    MAX_LENGTH = 1900
    chat_id = update.message.chat.id

    for i in range(0, len(text), MAX_LENGTH):
        chunk = text[i:i + MAX_LENGTH]

        await context.bot.send_message(
            chat_id=chat_id,
            text=chunk
        )

# Hàm xử lý các tin nhắn có dạng text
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
        max_completion_tokens= 1000
    )
    bot_message = chat_completion.choices[0].message.content
    chat_history.append([user_message,bot_message])
    chat_history = chat_history[-5:] # gioi han lich su chat tranh qua tai luong token cua api
    await send_long_message(update, context, bot_message)

async def photo(update : Update, context: ContextTypes.DEFAULT_TYPE):
    image_url = update.message.photo_url
    caption = update.message.caption or "Hãy phân tích ảnh này"
    chat_completion = client.chat.completions.create(
        model = 'qwen/qwen3.8-27b',
        messages = [
            {
                'role' :'user',
                'content' : [
                    {
                        "type" : 'text',
                        "text" : caption
                    },
                    {
                        "type" : "image_url",
                        "image_url" : {
                            "url" : image_url
                        }
                    }
                ]
            }
        ],
        max_completion_tokens = 1000
    )
    bot_messages = chat_completion.choices[0].message.content
    await send_long_message(update,context, bot_messages)

#Khoi tao ung dung gan API cua bot
application = ApplicationBuilder().token(BOT_TOKEN).build()


start_handler = CommandHandler('start', start) # them chuc nang khi ta bat dau ham start
application.add_handler(start_handler)

echo_handler =  MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
application.add_handler(echo_handler)

image_handler = MessageHandler(filters.PHOTO, photo)
application.add_handler(image_handler)

print("Bot is running...")
application.run_polling()

# Da sua lai hai phan loi cua zalo bot  gioi han dau ra tin nhan va gioi han chat_history cua api
#Them chuc nang tra loi tin nhan kem anh va caption