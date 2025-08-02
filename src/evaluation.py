import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import auc

def plot_qini_curve(y_true, treatment, uplift_scores_dict, figsize=(8, 6)):
    """
    绘制多个 uplift 模型的 Qini 曲线，并计算 AUC-Qini

    Args:
        y_true: 实际转化（0/1）
        treatment: 是否投放广告（0/1）
        uplift_scores_dict: 模型名称 -> uplift 分数的 dict
    """
    plt.figure(figsize=figsize)
    for model_name, df in uplift_scores_dict.items():
        uplift = df["uplift"].values
        qini_x, qini_y = compute_qini_curve(y_true, treatment, uplift)
        qini_auc = auc(qini_x, qini_y)
        plt.plot(qini_x, qini_y, label=f"{model_name} (AUC={qini_auc:.3f})")

    plt.plot([0, 1], [0, np.mean(y_true[treatment == 1])], 'k--', label='Random')
    plt.xlabel("Proportion of Population Targeted")
    plt.ylabel("Cumulative Incremental Conversion")
    plt.title("Qini Curve")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    # 保存图像
    output_dir = "reports/visualizations"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(f"{output_dir}/qini_comparison.png")
    
    plt.show()


def compute_qini_curve(y_true, treatment, uplift_score):
    """
    计算 Qini 曲线坐标

    Returns:
        qini_x, qini_y: Qini 曲线坐标点
    """
    df = pd.DataFrame({
        "y": y_true,
        "treatment": treatment,
        "uplift": uplift_score
    })
    df = df.sort_values("uplift", ascending=False).reset_index(drop=True)
    df["group"] = df.index / len(df)

    treated_y = df[df["treatment"] == 1]["y"].cumsum()
    control_y = df[df["treatment"] == 0]["y"].cumsum()
    uplift_cum = treated_y - control_y

    uplift_curve = uplift_cum.reindex(df[df["treatment"] == 1].index).fillna(method="ffill").fillna(0)
    qini_y = uplift_curve / uplift_curve.max()
    qini_x = df["group"][df["treatment"] == 1]

    return qini_x.values, qini_y.values


def uplift_at_k(y_true, treatment, uplift_score, k=0.3):
    """
    计算 Uplift@K：模拟只对 top-K 用户进行广告投放的增量转化

    Returns:
        uplift@k 分数
    """
    df = pd.DataFrame({
        "y": y_true,
        "treatment": treatment,
        "uplift": uplift_score
    })

    df_sorted = df.sort_values("uplift", ascending=False).reset_index(drop=True)
    cutoff = int(len(df_sorted) * k)
    df_topk = df_sorted.iloc[:cutoff]

    conv_treated = df_topk[df_topk["treatment"] == 1]["y"].sum()
    conv_control = df_topk[df_topk["treatment"] == 0]["y"].sum()

    uplift_k = conv_treated - conv_control
    return uplift_k


def evaluate_uplift(y_true, treatment, uplift_score_dict):
    """
    综合评估多个 uplift 模型，包括 Qini 曲线和 Uplift@K 输出

    Args:
        uplift_score_dict: 模型名称 -> uplift score DataFrame
    """
    print("Uplift@30% 投放结果：")
    for model_name, df in uplift_score_dict.items():
        score = uplift_at_k(y_true, treatment, df["uplift"], k=0.3)
        print(f"  - {model_name}: uplift@30% = {score:.2f}")

    plot_qini_curve(y_true, treatment, uplift_score_dict)
