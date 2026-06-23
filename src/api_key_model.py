
from openai import OpenAI

#dung model va api_key cua Groq.com
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    # Làm theo hướng dẫn trong bài, truy cập https://console.groq.com/keys để lấy API Key nha
    api_key='gsk_xxxxxxxxxxxxxxxxxxxxxxxxxx',
)
chat_completions = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Bạn có biết tiếng việt không?",
        },
        {
        "role" : "user",
        "content" : "Hay cho toi biet cach hat gioi",}
    ],
    model="qwen/qwen3-32b",
    stream=True
)

for chunk in chat_completions:
    print(chunk.choices[0].delta.content or "", end="")



#-----------------------------------------------------Neu muon cho thay toan bo response cung luc nhung co the bi
#timeout neu request qua lon
# chat_completion = client.chat.completions.create(
#     messages=[
#         {
#             "role": "user",
#             "content": "Hello. Who are you",
#         }
#     ],
#     model="gemma2-9b-it",
# )
#
# print(chat_completion.choices[0].message.content)






#================================================================ goi api cua anthropic
# from anthropic import Anthropic
#
# client = Anthropic(api_key="sk-ant-XXXXX")
#
# message = client.messages.create(
#     model="claude-sonnet-4-6",   # hoặc "claude-opus-4-7", "claude-haiku-4-5"
#     max_tokens=1024,
#     system="You are a friendly and flirty female tour guide.",
#     messages=[
#         {"role": "user", "content": "Thủ đô của Pháp là gì?"},
#     ],
# )

# print(message.content[0].text)

