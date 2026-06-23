# from transformers import AutoTokenizer
#
# tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3.3-8B-Instruct")
# messages = [
#     {
#         'role' : "system",
#         "content" : "You are a helpful assistant."
#     },
#     {
#         "role": "user",
#         "content": "What is France's capital?"
#     },
#     {
#         "role": "assistant",
#         "content": "France's capital is Paris."
#     }]
# prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=False)
# print(prompt)
messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": "What is France's capital?"
    },
    {
        "role": "assistant",
        "content": "France's capital is Paris."
    }
]

prompt = "\n".join(
    f"<|im_start|>{item['role']}\n{item['content']}<|im_end|>"
    for item in messages
)

print(prompt)


