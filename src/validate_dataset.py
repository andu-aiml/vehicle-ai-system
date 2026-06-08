from pathlib import Path

dataset = Path("../datasets/raw/plate-1")

images = {}

for ext in ["*.jpg", "*.png", "*.jpeg"]:
    for img in dataset.glob(ext):
        images[img.stem] = img.name

labels = {lbl.stem: lbl.name for lbl in dataset.glob("*.txt")}

missing_labels = []
missing_images = []

for img_stem in images:
    if img_stem not in labels:
        missing_labels.append(img_stem)

for lbl_stem in labels:
    if lbl_stem not in images:
        missing_images.append(lbl_stem)

print(f"Images: {len(images)}")
print(f"Labels: {len(labels)}")

print(f"Missing Labels: {len(missing_labels)}")
print(f"Missing Images: {len(missing_images)}")

if missing_labels:
    print("\nImages without labels:")
    print(missing_labels[:10])

if missing_images:
    print("\nLabels without images:")
    print(missing_images[:10])