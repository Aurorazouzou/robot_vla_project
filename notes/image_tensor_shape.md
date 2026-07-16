# 图像预处理维度变化记录

## 本次测试信息

测试图片：`data/test_images/demo.jpg`

原始图像尺寸：`1920 × 1280`

## 数据变化

| 处理阶段 | 对象类型 | 尺寸/形状 | 数据类型 | 数值范围 |
| --- | --- | --- | --- | --- |
| 原始图像 | PIL Image | `1920 × 1280`，顺序为 `W × H` | 图像像素 | `0～255` |
| Resize 后 | PIL Image | `224 × 224`，顺序为 `W × H` | 图像像素 | `0～255` |
| ToTensor 后 | `torch.Tensor` | `torch.Size([3, 224, 224])`，顺序为 `C × H × W` | `torch.float32` | `[0.0784, 1.0000]` |
| Normalize 后 | `torch.Tensor` | `torch.Size([3, 224, 224])`，顺序为 `C × H × W` | `torch.float32` | `[-0.8431, 1.0000]` |
| Batch 后 | `torch.Tensor` | `torch.Size([1, 3, 224, 224])`，顺序为 `B × C × H × W` | `torch.float32` | 与 Normalize 后相同 |

## 结论

1. PIL 图像的尺寸显示顺序是 `W × H`，而 PyTorch 图像 Tensor 通常使用 `C × H × W` 的维度顺序。

2. `ToTensor()` 不只是把 PIL 图像转换为 Tensor，还会将维度顺序从图像格式转换为 `C × H × W`，将数据类型转换为 `torch.float32`，并通常把像素值从 `0～255` 缩放到 `0～1`。

3. `unsqueeze(0)` 会在最前面加入 batch 维度，使单张图像从 `C × H × W` 变成 `1 × C × H × W`。这里的 `1` 表示这一批中只有一张图片，不是颜色通道。