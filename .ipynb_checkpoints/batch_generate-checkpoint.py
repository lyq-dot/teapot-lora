import torch
from diffusers import StableDiffusionPipeline
import os

# ====== 配置 ======
base_model = "runwayml/stable-diffusion-v1-5"
lora_path = "/root/exp_teapot"   # 你的LoRA路径
output_dir = "./outputs_batch"

os.makedirs(output_dir, exist_ok=True)

device = "cuda" if torch.cuda.is_available() else "cpu"

# ====== 加载模型 ======
pipe = StableDiffusionPipeline.from_pretrained(
    base_model,
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)

pipe.load_lora_weights(lora_path)
pipe.to(device)

# ====== prompt分类 ======
prompts = {
    "base": "a traditional Chinese teapot, clay material",
    "modern": "modern minimalist teapot, white background",
    "scene": "teapot on wooden table, tea ceremony",
    "detail": "ultra detailed teapot, 4k, best quality",
    "creative": "fantasy teapot, artistic style"
}

steps = 40
guidance = 8.5
num_images = 4

# ====== 批量生成 ======
for name, prompt in prompts.items():
    folder = os.path.join(output_dir, name)
    os.makedirs(folder, exist_ok=True)

    print(f"\nGenerating: {name}")

    for i in range(num_images):
        generator = torch.manual_seed(i)

        image = pipe(
            prompt,
            num_inference_steps=steps,
            guidance_scale=guidance,
            generator=generator
        ).images[0]

        save_path = f"{folder}/{i}.png"
        image.save(save_path)
        print(f"Saved: {save_path}")

print("\n✅ 全部生成完成！")
