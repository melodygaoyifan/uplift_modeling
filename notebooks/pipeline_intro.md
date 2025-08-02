

# uplift\_model\_pipeline.md – Uplift 建模全流程说明文档

## 概述

本文件介绍了一个完整的 Causal Uplift Modeling Pipeline，用于评估广告投放对用户行为的因果影响，并制定精准投放策略以最大化 ROI。整个流程模拟了实际营销团队的策略制定过程，从数据处理到建模评估和策略优化，均对接真实业务场景。

---

## 流程结构

本流程包含以下五个阶段：

### 1. 数据加载与初步探索

* 从 CSV 文件加载 realistic 样本数据；
* 分析 treatment 与 control 的用户比例；
* 初步计算各渠道转化率和特征分布，为后续建模提供直觉支撑。

### 2. 数据预处理

* 将 `exposure_time` 是否为空转换为是否曝光的标记；
* 对 `gender`, `geo_region`, `device_type` 等分类变量进行 One-Hot 编码；
* 数值特征进行缺失值填补；
* 可视化关键字段在 treatment/control 下的分布差异，判断实验设计是否合理。

### 3. 训练多个 Uplift 模型

* T-Learner：分组建模，预测转化概率差；
* X-Learner：CausalML 实现，适用于非平衡样本；
* Uplift Random Forest：直接建模 uplift 的树模型；
* 输出每个用户的 uplift 预测得分（即该广告对该用户的潜在影响）。

### 4. 模型评估

* 绘制 Qini 曲线，观察不同模型的排序能力；
* 计算 uplift\@30%，观察只对前 30% 高分用户投放时的潜在收益；
* 分析 uplift 分数的分布情况，判断模型是否产生结构性偏差。

### 5. 策略模拟与收益分析

* 模拟逐步增加投放用户覆盖率（如 5%, 10%, ..., 50%）；
* 分别计算对应覆盖率下的增量转化数与增量收益；
* 输出 ROI 提升曲线，帮助营销团队制定“投给谁”“投多少”的策略门槛。

---

## 输出内容

本流程最终输出如下内容用于分析和业务决策：

* 各 uplift 模型的预测分布与性能评估；
* Qini 曲线图及每个模型的 AUC 指标；
* uplift\@K 指标对不同模型排序能力的量化；
* 策略模拟图，展示投放覆盖率 vs 增益 的变化关系；
* 用户级别的 uplift 排序得分，可用于实际投放系统对接。

---

## 适用场景

本流程适用于以下业务场景：

* 数字广告投放预算优化；
* CRM 系统中的用户分群与定向营销；
* 多渠道转化归因分析；
* 产品推荐中干预效果评估；
* 任意带有实验/非实验标记的二分类转化任务。

---

## 技术栈

* Python 3.x
* CausalML (Meta Learner, Tree-based Models)
* XGBoost, LightGBM
* pandas, numpy, scikit-learn
* matplotlib, seaborn
* YAML（配置驱动执行）

---



