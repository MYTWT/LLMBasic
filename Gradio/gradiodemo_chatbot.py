# import gradio as gr
#
# def load():
#     return [
#         {"role": "user", "content": "Can you show me some media?"},
#         {"role": "assistant", "content": "Here's an audio clip:"},
#         {"role": "assistant", "content": gr.Audio("https://github.com/gradio-app/gradio/raw/main/gradio/media_assets/audio/audio_sample.wav")},
#         {"role": "assistant", "content": "And here's a video:"},
#         {"role": "assistant", "content": gr.Video("https://github.com/gradio-app/gradio/raw/main/gradio/media_assets/videos/world.mp4")}
#     ]
#
# with gr.Blocks() as demo:
#     chatbot = gr.Chatbot()
#     button = gr.Button("Load audio and video")
#     button.click(load, None, chatbot)
#
# demo.launch()
# Phan tren la Tim hieu ve gr.Chat bot *************************************************************************************************************************

import gradio as gr
from dotenv import load_dotenv
import os
from openai import OpenAI
load_dotenv()

client =OpenAI(
    base_url= 'https://api.groq.com/openai/v1',
    api_key= os.getenv('GROQ_API_KEY')
)

def chat(message, chat_history):
    messages = [
        {
            "role": item["role"],
            "content": item["content"]
        }
        for item in chat_history
    ]
    messages.append({
        'role' : 'user',
        'content' : message
    }
    )
    chat_completion = client.chat.completions.create(
        messages= messages,
        model = "openai/gpt-oss-120b",
        stream =True
    )
    chat_history.append({
        'role' : 'user',
        'content' : message
    })
    chat_history.append({
        'role' : 'assistant',
        'content' : 'Loading...'
    })
    yield "", chat_history # tra ve mot gia tri ham van tiep tuc chay
    chat_history[-1]['content'] = ""
    for chunk in chat_completion:
        delta = chunk.choices[0].delta.content or ""
        chat_history[-1]['content'] += delta
        yield "", chat_history
    return "" , chat_history

with gr.Blocks() as demo:
    gr.Markdown("Chat cùng với MYTWT")
    message = gr.Textbox(label= 'Nhập tin nhắn của bạn')
    chatbot = gr.Chatbot(label = 'MYTWT:')
    message.submit(chat, [message,chatbot], [message,chatbot])

demo.launch(share = True)
