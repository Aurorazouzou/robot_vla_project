from pathlib import Path

import matplotlib.pyplot as plt
import torch
from PIL import Image 
from torchvision import transforms

input_path = Path("data/test_images/demo.jpg")
output_path = Path("outputs/image_preprocess_comparison.png")

print(input_path) 
print(output_path)
print(input_path.exists()) 
#task3
if not input_path.exists(): 
    raise FileNotFoundError(f"输入图片不存在: {input_path}")
    
image = Image.open(input_path)
image = image.convert("RGB")
print(f"图像类型: {type(image)}")
print(f"图像模式: {image.mode}")
print(f"原始尺寸(W, H): {image.size}")
#task4
resize_transform = transforms.Resize((224,224))
resized_image = resize_transform(image)
print(f"缩放后的尺寸(W,H): {resized_image.size}")
#task5
to_tensor = transforms.ToTensor()
tensor_image = to_tensor(resized_image)
print(f"Tensor类型： {type(tensor_image)}")
print(f"Tensor形状:{tensor_image.shape}")
print(f"Tensor数据类型：{tensor_image.dtype}")
print(f"最小值：{tensor_image.min().item():.4f}")#取出数值，保留四位小数
print(f"最大值：{tensor_image.max().item():.4f}")#取出数值，保留四位小数
#task6
normalize_transform = transforms.Normalize(mean = [0.5,0.5,0.5],std = [0.5,0.5,0.5])
normalized_image = normalize_transform(tensor_image)
print(f"normalize前形状:{tensor_image.shape}")
print(f"normalize后形状:{normalized_image.shape}")
print(f"normalize前数值范围:"f"[{tensor_image.min().item():.4f},{tensor_image.max().item():.4f}]")
print(f"normalize后数值范围:"f"[{normalized_image.min().item():.4f},{normalized_image.max().item():.4f}]")
#task7
batch_image = normalized_image.unsqueeze(0)
print(f"batch前的形状:{normalized_image.shape}")
print(f"batch后的形状:{batch_image.shape}")
#task8
output_path.parent.mkdir(parents=True, exist_ok=True)
figure, axes = plt.subplots(1,2)
axes[0].imshow(image)
axes[1].imshow(resized_image)
axes[0].set_title("Original Image")
axes[1].set_title("Resized Image")
axes[0].axis("off")
axes[1].axis("off")
figure.tight_layout()
figure.savefig(output_path)
plt.close(figure)