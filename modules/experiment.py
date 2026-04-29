import pandas as pd
import matplotlib.pyplot as plt

# 解决中文乱码
plt.rcParams["font.sans-serif"] = ["SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

class ExperimentAnalyzer:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)

    def plot_curve(self, x_col, y_col, save_path):
        plt.figure(figsize=(10, 5))
        plt.plot(self.df[x_col], self.df[y_col], marker="o", linewidth=2, color="#2E86AB")
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.title(f"{y_col} 变化曲线", fontsize=14)
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        plt.close()