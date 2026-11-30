from datasets import load_dataset
from pathlib import Path

# Load dataset
dataset = load_dataset("huggan/wikiart", split="train")

# Output directory
output_dir = Path("wikiart_portraits")
output_dir.mkdir(exist_ok=True)

# Filter portraits (genre ID 6)
portraits = dataset.filter(
    lambda x: x["genre"] == 6
)

print(f"Found {len(portraits)} portraits")

# Save images
for i, painting in enumerate(portraits):
    image = painting["image"]

    if image is not None:
        image.save(output_dir / f"portrait_{i:05d}.jpg")

print("Finished!")