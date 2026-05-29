<img width="1942" height="1028" alt="8d51adf221857c1efa5d22c82112712" src="https://github.com/user-attachments/assets/b9bb92c5-f0f7-4f30-a31f-f5d9996105b2" /># 🫖 Teapot LoRA Project

## 项目简介
使用 Stable Diffusion + LoRA 微调生成中国茶壶图像

## 功能
- LoRA微调
- 批量生成测试
- Gradio UI界面
- 茶壶图片生成
## 模型结构
Base Model: Stable Diffusion v1.5
Fine-tuning: LoRA
## 训练参数调整
学习率由1e-4（容易崩）调整为1e-5（最稳定）
## 创新点
- 采用LoRA轻量化微调方法
- 由于数据集图片较少，整理并构建茶壶训练数据集，支持多Prompt自动生成与结果保存
## 使用方法
### 1. 安装依赖
```bash
pip install -r requirements.txt
