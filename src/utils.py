import os
import joblib
import yaml
import matplotlib.pyplot as plt
import seaborn as sns

def save_model(model, path):
    """
    保存模型到指定路径
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(model, path)
    print(f"[✅] 模型已保存到 {path}")

def load_model(path):
    """
    加载保存的模型
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"模型文件不存在: {path}")
    return joblib.load(path)

def log_message(msg, prefix="[INFO]"):
    """
    简易日志输出
    """
    print(f"{prefix} {msg}")

def plot_feature_distribution(df, feature_cols, treatment_col='treatment'):
    """
    可视化不同 treatment 组下的特征分布，用于诊断是否样本均衡
    """
    for col in feature_cols:
        if df[col].nunique() > 10:
            continue  # 排除连续型太复杂的变量
        plt.figure(figsize=(6, 4))
        sns.countplot(data=df, x=col, hue=treatment_col)
        plt.title(f"Feature: {col} by Treatment")
        plt.legend(title=treatment_col)
        plt.tight_layout()
        plt.show()

def plot_uplift_distribution(uplift_score_df, bins=30):
    """
    绘制 uplift score 分布
    """
    plt.figure(figsize=(6, 4))
    sns.histplot(uplift_score_df["uplift"], bins=bins, kde=True)
    plt.title("Uplift Score Distribution")
    plt.xlabel("Uplift Score")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def load_config(path):
    """
    加载 YAML 配置文件
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"配置文件不存在: {path}")
    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config
