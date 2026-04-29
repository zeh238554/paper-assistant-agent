# 学术论文全流程辅助 Agent
一站式论文辅助工具：文献调研 + 实验分析 + LaTeX论文自动生成

## 安装依赖
pip install -r requirements.txt

## 快速使用
### 1. 文献检索
python main.py literature --query "联邦学习 图像分类" --max 15

### 2. 实验绘图
python main.py experiment --data experiment.csv --x Epoch --y F1_Score

### 3. 生成论文
python main.py latex --title "基于联邦学习的图像分类研究" --author "你的名字" --abstract "本文提出一种..."