# Import các thư viện cần thiết
from sympy.physics.units import temperature
from transformers import AutoModelForCausalLM, AutoTokenizer

# Load model và tokenizer (tokenizer là gì mình sẽ giải thích ở bài sau nhé)
tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2", pad_token_id=tokenizer.eos_token_id)

# Tạo input cho model, chuẩn bị cho việc dự đoán
model_inputs = tokenizer('My name is MYTWT', return_tensors='pt')
# greedy_output
# Dự đoán 40 token tiếp theon
# greedy_output = model.generate(**model_inputs, max_new_tokens=40)
# # de bo qua chuoi tu tot
# # In kết quả ra
# print(tokenizer.decode(greedy_output[0], skip_special_tokens=True)
# Nhuoc diem bo qua chuoi tu tot nhat
#-------------------------------------------------------------------------------
# beam decoding
# beam_output = model.generate(**model_inputs, max_new_tokens = 50, num_beams = 5, early_stopping = True)
# print(tokenizer.decode(beam_output[0], skip_special_tokens = True))
# nhuoc diem co the lap cau, lap tu
#---------------------------------------------------------------------------------
sample_out = model.generate(**model_inputs, max_new_tokens = 40, temperature = 0.3,top_k=5,top_p =0.9,do_sample =True)
print(tokenizer.decode(sample_out[0], skip_special_tokens = True))







## Chay Tren Terminal voi python tencuafile


