import torch
from diffusers import StableDiffusionPipeline
import gradio as gr

# ===== 路径 =====
base_model = "runwayml/stable-diffusion-v1-5"
lora_path = "/root/exp_teapot"   # ⭐你的训练输出目录

# ===== 加载模型 =====
pipe = StableDiffusionPipeline.from_pretrained(
    base_model,
    torch_dtype=torch.float16
)

pipe = pipe.to("cuda")

# ===== 加载 LoRA（关键）=====
pipe.load_lora_weights(lora_path)

# ===== 推理函数 =====
def generate(prompt, steps, scale):
    image = pipe(
        prompt,
        num_inference_steps=int(steps),
        guidance_scale=float(scale)
    ).images[0]
    return image

# ===== UI界面 =====
demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Textbox(label="输入描述", placeholder="a traditional Chinese teapot"),
        gr.Slider(10, 50, value=30, label="Steps"),
        gr.Slider(1, 15, value=7.5, label="Guidance Scale")
    ],
    outputs=gr.Image(label="生成结果"),
    title="🫖 茶壶生成模型（LoRA版）",
    description="输入描述，生成茶壶图像（未合并LoRA）"
)

# ===== 启动 =====
demo.launch(server_name="0.0.0.0", server_port=6006)
