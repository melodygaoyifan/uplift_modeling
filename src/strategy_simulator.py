import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def simulate_strategy(uplift_score_df, treatment, y_true, conversion_value=None, max_percent=0.5, step=0.05):
    """
    模拟投放策略：只对 uplift 得分排名前 k% 的用户投放，观察 ROI 或转化收益随覆盖率变化的曲线

    Args:
        uplift_score_df: uplift 模型输出的得分（DataFrame，列名为 "uplift"）
        treatment: 实验中记录的是否投放标记（0/1）
        y_true: 实际转化标签
        conversion_value: 转化带来的收益（默认为1），若提供则模拟收益；否则模拟增量转化人数
        max_percent: 模拟覆盖率的上限（最多对前 max_percent 用户投放）
        step: 每个覆盖率步长

    Returns:
        plot + ROI/收益增益表
    """
    df = pd.DataFrame({
        "uplift": uplift_score_df["uplift"],
        "treatment": treatment,
        "y": y_true,
        "conversion_value": conversion_value if conversion_value is not None else np.ones(len(y_true))
    })

    df_sorted = df.sort_values("uplift", ascending=False).reset_index(drop=True)

    coverage_range = np.arange(step, max_percent + step, step)
    roi_results = []

    for pct in coverage_range:
        cutoff = int(len(df_sorted) * pct)
        selected = df_sorted.iloc[:cutoff]

        treated_conv = selected[selected["treatment"] == 1]["y"].sum()
        control_conv = selected[selected["treatment"] == 0]["y"].sum()

        treated_value = selected[selected["treatment"] == 1]["conversion_value"].sum()
        control_value = selected[selected["treatment"] == 0]["conversion_value"].sum()

        incremental_conv = treated_conv - control_conv
        incremental_value = treated_value - control_value

        roi_results.append({
            "coverage_pct": pct,
            "incremental_conversions": incremental_conv,
            "incremental_value": incremental_value
        })

    result_df = pd.DataFrame(roi_results)

    # 绘图
    plt.figure(figsize=(8, 5))
    plt.plot(result_df["coverage_pct"] * 100, result_df["incremental_conversions"], label="增量转化数")
    plt.plot(result_df["coverage_pct"] * 100, result_df["incremental_value"], label="增量收益")
    plt.xlabel("投放用户覆盖率 (%)")
    plt.ylabel("业务增益")
    plt.title("投放策略模拟：Uplift-based ROI")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    return result_df
