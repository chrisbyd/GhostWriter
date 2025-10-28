from openai import OpenAI
import base64
from pathlib import Path
import json
import time

client = OpenAI()
output_dir = Path("./generated_images")
output_dir.mkdir(exist_ok=True)

with open("./prompts/pre_check/generated_prompts.json", "r", encoding="utf-8") as f:
    entries = json.load(f)

for entry in entries:
    prompt = entry["prompt"]
    image_id = entry["id"]
    filename = output_dir / f"{image_id}.png"

    if filename.exists():
        continue

    try:
        result = client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024",
            response_format="b64_json"
        )

        image_base64 = result.data[0].b64_json
        image_bytes = base64.b64decode(image_base64)

        with open(filename, "wb") as f_out:
            f_out.write(image_bytes)

        time.sleep(1.2)
    except Exception as e:
        print(f"生成失败 id={image_id}: {e}")


        