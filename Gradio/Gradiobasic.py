import gradio as gr

def greet(name, intensity):
    return "Hello " + name + " day la giao dien co ban cua " + "hehe" * intensity

demo = gr.Interface(
    fn = greet,
    inputs= [
        gr.Textbox(label = 'Nhạp tên của bạn'),
        gr.Slider(label = 'Số lần lặp', maximum= 10, minimum= 1, step= 1)
    ],
    outputs= [
        gr.Textbox(label = 'Lời chào')
    ],
)

demo.launch(share =True)