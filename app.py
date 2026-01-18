import torch
from diffusers import StableDiffusionPipeline
import gradio as gr

MODEL_ID = "runwayml/stable-diffusion-v1-5"

def generate(prompt):
    image = pipe(prompt).images[0]
    return image

device = "cuda" if torch.cuda.is_available() else "cpu"

pipe = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)
pipe = pipe.to(device)

interface = gr.Interface(
    fn=generate,
    inputs="text",
    outputs="image",
    title="PixelForge AI",
    description="GPU-powered text-to-image generation using Stable Diffusion on AIDP"
)

interface.launch()
