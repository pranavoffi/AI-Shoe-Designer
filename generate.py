#perfect
# import os
# import torch
# from diffusers import StableDiffusionPipeline
#
# # Constants
# MODEL_ID = "stabilityai/stable-diffusion-2-1"
# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# OUTPUT_DIR = "generated_images"
# os.makedirs(OUTPUT_DIR, exist_ok=True)
#
# # Load the model once
# print("🔄 Loading Stable Diffusion model...")
# pipe = StableDiffusionPipeline.from_pretrained(
#     MODEL_ID,
#     torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
# )
# pipe.to(DEVICE)
# print("✅ Model loaded and ready.")
#
#
# def generate_image(prompt: str, filename: str = "output.png", steps: int = 100, scale: float = 12.0) -> str:
#     """Generate an image from a prompt and save it."""
#     print(f"🎨 Generating image for prompt: {prompt}")
#     try:
#         result = pipe(prompt, num_inference_steps=steps, guidance_scale=scale)
#         filepath = os.path.join(OUTPUT_DIR, filename)
#         result.images[0].save(filepath)
#         print(f"✅ Image saved at: {filepath}")
#         return filepath
#     except Exception as e:
#         print(f"❌ Error during image generation: {e}")
#         return ""
#
#
# # Example usage
# if __name__ == "__main__":
#     test_prompt = "Retro-style ankle boot with bold snake pattern in deep blue and black, leather and snake skin mix, moderate heel, laced."
#     generate_image(test_prompt, filename="shoe_output.png")










# import os
# import torch
# from diffusers import StableDiffusionPipeline
#
# # Constants
# MODEL_ID = "stabilityai/stable-diffusion-2-1"
# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# OUTPUT_DIR = "generated_images"
# os.makedirs(OUTPUT_DIR, exist_ok=True)
#
# # Load the model once
# print("🔄 Loading Stable Diffusion model...")
# pipe = StableDiffusionPipeline.from_pretrained(
#     MODEL_ID,
#     torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
# )
# pipe.to(DEVICE)
# print("✅ Model loaded and ready.")
#
#
# def generate_image(
#     prompt: str,
#     filename: str = "output.png",
#     steps: int = 90,
#     scale: float = 12.0,
#     negative_prompt: str = "blurry, noisy, low quality, back view, cropped, out of frame, bad composition"
# ) -> str:
#     """Generate an image from a prompt and save it."""
#     print(f"🎨 Generating image for prompt: {prompt}")
#     try:
#         result = pipe(
#             prompt=prompt,
#             negative_prompt=negative_prompt,
#             num_inference_steps=steps,
#             guidance_scale=scale
#         )
#         filepath = os.path.join(OUTPUT_DIR, filename)
#         result.images[0].save(filepath)
#         print(f"✅ Image saved at: {filepath}")
#         return filepath
#     except Exception as e:
#         print(f"❌ Error during image generation: {e}")
#         return ""
#
#
# # Example usage
# if __name__ == "__main__":
#     test_prompt = "Retro-style ankle boot with bold snake pattern in deep blue and black, leather and snake skin mix, moderate heel, laced."
#     generate_image(test_prompt, filename="shoe_output.png")





#finilized
import os
import torch
from diffusers import StableDiffusionPipeline

# Constants
MODEL_ID = "stabilityai/stable-diffusion-2-1"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
OUTPUT_DIR = "./generated_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load the model once
print("🔄 Loading Stable Diffusion model...")
pipe = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
)
pipe.to(DEVICE)
print("✅ Model loaded and ready.")


def generate_image(
    prompt: str,
    filename: str = "output.png",
    steps: int = 60,
    scale: float = 10.0,
    height: int = 768,
    width: int = 768 ,
    negative_prompt: str = "blurry, noisy, low quality, back view, cropped, out of frame, bad composition, more than 2 shoe image, extra limbs, extra legs, duplicate feet, deformed feet, malformed anatomy, disfigured, mutation, long legs, disconnected limbs, poorly drawn, fused shoes, bad anatomy, cloned legs, ugly"
) -> str:
    """Generate an image from a prompt and save it."""
    print(f"🎨 Generating image for prompt: {prompt}")
    try:
        result = pipe(
            prompt=prompt,
            negative_prompt=negative_prompt,
            num_inference_steps=steps,
            guidance_scale=scale,
            height=height,
            width=width
        )
        filepath = os.path.join(OUTPUT_DIR, filename)
        result.images[0].save(filepath)
        print(f"✅ Image saved at: {filepath}")
        return filepath
    except Exception as e:
        print(f"❌ Error during image generation: {e}")
        return ""


# Example usage
if __name__ == "__main__":
    test_prompt = "A modern sneaker with bold red and white coloring, clean lines, edgy angles, mesh panels, and metallic accents. The sleek silhouette features a ruggedly stylish build with a durable rubber sole that provides optimal grip for concert or festival grounds. Sleek styling, vibrant color combination, innovative lacing system, dynamic angle of view."

    generate_image(test_prompt, filename="shoe_output.png")















# 2 image at 1 run

#
# import os
# import torch
# from diffusers import StableDiffusionPipeline
#
# # Constants
# MODEL_ID = "stabilityai/stable-diffusion-2-1"
# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# OUTPUT_DIR = "generated_images"
# os.makedirs(OUTPUT_DIR, exist_ok=True)
#
# # Load the model once
# print("🔄 Loading Stable Diffusion model...")
# pipe = StableDiffusionPipeline.from_pretrained(
#     MODEL_ID,
#     torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
# )
# pipe.to(DEVICE)
# print("✅ Model loaded and ready.")
#
#
#
# def generate_image(
#     prompt: str,
#     filename_prefix: str = "output",
#     steps: int = 50,
#     scale: float = 10.0,
#     height: int = 768,
#     width: int = 768,
#     num_images: int = 2,
#     negative_prompt: str = "blurry, noisy, low quality, back view, cropped, out of frame, bad composition, more than 2 shoe image, extra limbs, extra legs, duplicate feet, deformed feet, malformed anatomy, disfigured, mutation, long legs, disconnected limbs, poorly drawn, fused shoes, bad anatomy, cloned legs, ugly"
# ) -> list:
#     """Generate multiple images from a prompt and save them."""
#     print(f"🎨 Generating {num_images} images for prompt: {prompt}")
#     try:
#         result = pipe(
#             prompt=[prompt] * num_images,
#             negative_prompt=[negative_prompt] * num_images,
#             num_inference_steps=steps,
#             guidance_scale=scale,
#             height=height,
#             width=width,
#         )
#         filepaths = []
#         for i, image in enumerate(result.images):
#             filepath = os.path.join(OUTPUT_DIR, f"{filename_prefix}_{i+1}.png")
#             image.save(filepath)
#             filepaths.append(filepath)
#             print(f"✅ Saved: {filepath}")
#         return filepaths
#     except Exception as e:
#         print(f"❌ Error: {e}")
#         return []
#
#
#
# if __name__ == "__main__":
#     test_prompt = "3D render photorealistic sneaker with glossy red and blue metallic leather, premium material"
#     generate_image(test_prompt, filename_prefix="shoe_output")






# #optimized
#
# import os
# import torch
# import streamlit as st
# from diffusers import StableDiffusionPipeline
#
# MODEL_ID = "stabilityai/stable-diffusion-2-1"
# DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# OUTPUT_DIR = "generated_images"
# os.makedirs(OUTPUT_DIR, exist_ok=True)
#
# @st.cache_resource
# def load_sd_pipeline():
#     print("🔄 Loading Stable Diffusion model...")
#     pipe = StableDiffusionPipeline.from_pretrained(
#         MODEL_ID,
#         torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
#     )
#     pipe.to(DEVICE)
#     print("✅ Model loaded and ready.")
#     return pipe
#
# def generate_image(
#     prompt: str,
#     filename: str = "output.png",
#     steps: int = 60,
#     scale: float = 10.0,
#     height: int = 1024,
#     width: int = 1024,
#     negative_prompt: str = "blurry, noisy, low quality, back view, cropped, out of frame, bad composition, more than 2 shoe image, extra limbs, extra legs, duplicate feet, deformed feet, malformed anatomy, disfigured, mutation, long legs, disconnected limbs, poorly drawn, fused shoes, bad anatomy, cloned legs, ugly"
# ) -> str:
#     print(f"🎨 Generating image for prompt: {prompt}")
#     try:
#         pipe = load_sd_pipeline()
#         result = pipe(
#             prompt=prompt,
#             negative_prompt=negative_prompt,
#             num_inference_steps=steps,
#             guidance_scale=scale,
#             height=height,
#             width=width
#         )
#         filepath = os.path.join(OUTPUT_DIR, filename)
#         result.images[0].save(filepath)
#         print(f"✅ Image saved at: {filepath}")
#         return filepath
#     except Exception as e:
#         print(f"❌ Error during image generation: {e}")
#         return ""
