# Import các thư viện cần thiết
from transformers import AutoModelForCausalLM, AutoTokenizer

# Load model và tokenizer (tokenizer là gì mình sẽ giải thích ở bài sau nhé)
tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2", pad_token_id=tokenizer.eos_token_id)

# Tạo input cho model, chuẩn bị cho việc dự đoán
model_inputs = tokenizer('My name is MyTwT', return_tensors='pt')

# Dự đoán 40 token tiếp theo
greedy_output = model.generate(**model_inputs, max_new_tokens=40)

# In kết quả ra
print(tokenizer.decode(greedy_output[0], skip_special_tokens=True))

## Chay Tren Terminal voi python tencuafile


