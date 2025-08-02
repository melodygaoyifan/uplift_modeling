# 📦 `src/` 目录结构与函数说明

该目录包含项目中核心的功能模块，涵盖数据预处理、Uplift 建模、评估、策略模拟与通用工具函数。以下是各模块的职责与函数级说明：

---

## 🔹 `data_preprocessing.py` - 数据预处理模块

用于清洗、编码、转换原始数据，准备建模特征。

### 函数说明

- `preprocess_data(df)`
  - 作用：对数据进行清洗与编码，提取用于建模的特征矩阵 `X`，处理标志 `treatment`，转化标签 `y`。
  - 核心逻辑：
    - 替换 `exposure_time` 为二值是否曝光；
    - 类别变量 One-Hot 编码；
    - 数值变量缺失值填充；
    - 删除无关列如 `user_id`, `conversion_value`, `ad_id` 等。

---

## 🔹 `uplift_models.py` - Uplift建模模块

训练并输出多个 uplift 模型，包括元学习与树模型方法。

### 函数说明

- `train_uplift_models(X, treatment, y)`
  - 作用：训练并返回多个 uplift 模型及其预测的 uplift 得分；
  - 支持模型：
    - T-Learner（双模型 + XGBoost）
    - X-Learner（使用 CausalML）
    - Uplift Random Forest（使用 CausalML）
  - 返回值：
    - `model_dict`：模型实例
    - `uplift_score_dict`：各模型对应的 uplift 预测得分

---

## 🔹 `evaluation.py` - 模型评估模块

用于评估 uplift 模型效果，包含 Qini 曲线与 Uplift@K 指标。

### 函数说明

- `evaluate_uplift(y_true, treatment, uplift_score_dict)`
  - 综合评估多个模型，输出 Uplift@30%，绘制 Qini 曲线。
- `uplift_at_k(y_true, treatment, uplift_score, k)`
  - 计算 top-K 用户覆盖下的增量转化收益（提升效果）。
- `plot_qini_curve(...)`
  - 多模型 Qini 曲线可视化，并计算 AUC。
- `compute_qini_curve(...)`
  - 构建 Qini 曲线点对，计算累积 uplift。

---

## 🔹 `strategy_simulator.py` - 策略模拟模块

模拟不同覆盖率下的投放效果，辅助策略决策。

### 函数说明

- `simulate_strategy(uplift_score_df, treatment, y_true, conversion_value=None, max_percent=0.5, step=0.05)`
  - 作用：只对 uplift 排名前K%的用户投放广告，模拟其 ROI 或增量收益；
  - 输出：覆盖率 vs 增量收益 / 增量转化折线图，返回 DataFrame 结果；
  - 用于：策略优化与业务展示报告。

---

## 🔹 `utils.py` - 工具模块

包含通用功能，如模型保存、日志记录、分布可视化等。

### 函数说明

- `save_model(model, path)`
  - 保存任意 sklearn/causalml 模型到本地
- `load_model(path)`
  - 加载模型文件
- `log_message(msg, prefix)`
  - 轻量日志打印
- `plot_feature_distribution(df, feature_cols, treatment_col)`
  - 统计不同 treatment 下的类别特征分布
- `plot_uplift_distribution(uplift_score_df)`
  - 查看模型打分分布（是否偏斜/集中）
- `load_config(path)`
  - 从 YAML 文件加载配置（用于 run.py）

---

✅ 本模块集成支持工业级因果模型全流程，结构清晰、可扩展、可部署。
