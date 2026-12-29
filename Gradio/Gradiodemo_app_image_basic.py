from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import requests
import gradio as gr


processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

def generate_caption(raw_image: Image) -> str:
    inputs = processor(raw_image, return_tensors="pt")
    outputs = model.generate(**inputs)
    caption = processor.decode(outputs[0], skip_special_tokens=True)
    return caption

image_url = 'https://storage.googleapis.com/petbacker/images/blog/2017/dog-and-cat-cover.jpg'
image = Image.open(requests.get(image_url, stream = True).raw)

demo = gr.Interface(
    fn = generate_caption,
    inputs = [gr.Image(label = 'Nhận ảnh đầu vào')],
    outputs = gr.Textbox(label = 'Chú Thích'),
    title = "Nhận diện ảnh cùng Blip",
)

demo.launch(share =True)

