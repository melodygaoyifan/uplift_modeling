# Causal Uplift Modeling for ROI Optimization in Digital Advertising

本项目构建了一个完整的因果机器学习系统，用于精准评估广告投放的真实效果（uplift），并据此制定最优投放策略，从而最大化 ROI（投资回报率）。

项目覆盖数据预处理、Uplift 模型建模、多模型评估、策略模拟等完整工业流程，适用于电商、金融、SaaS 等行业的精准营销场景。

## 项目目标

- 利用真实或准实验数据估计广告的个体化因果影响（CATE）
- 识别“被广告影响才会转化”的高价值用户群体
- 基于 uplift score 排序投放，实现最优预算分配
- 提升整体 ROI，避免浪费在“自然转化”或“无法被影响”的用户身上

## 项目结构

```
uplift_ads_roi_project/
├── data/
│   ├── processed/
│   ├── realistic_sample_data.csv
│   └── realistic_sample_data_description.md
├── notebooks/
│   └── uplift_model_pipeline.ipynb
├── src/
│   ├── data_preprocessing.py
│   ├── uplift_models.py
│   ├── evaluation.py
│   ├── strategy_simulator.py
│   ├── utils.py
│   └── src_module_documentation.md
├── reports/
│   ├── visualizations/
│   └── uplift_summary_report.md
├── configs/
│   └── model_config.yaml
├── outputs/
├── run.py
├── requirements.txt
└── README.md
```

## 创建虚拟环境并安装依赖（Windows Powershell为例）

1. 打开Vscode， 打开Terminal， 默认选择Powershell，克隆项目到本地
```bash
git clone https://github.com/oag-career/uplift_ads_roi_project.git
```

2. 进入项目目录
```bash
cd uplift_ads_roi_project
```

3. 使用 venv 创建虚拟环境：
```bash
python venv -m uplift-env
```

4. 激活虚拟环境
```bash
.\uplift-env\Scripts\Activate.ps1   
```

5. 安装依赖包
```bash
pip install -r requirements.txt
```

## 使用方法

### 方法一：命令行一键运行

```bash
python run.py --config configs/model_config.yaml
```

### 方法二：打开 Notebook 逐步运行

```bash
notebooks/uplift_model_pipeline.ipynb
```

## 支持的模型与评估指标

| 模型方法        | 描述 |
|-----------------|------|
| T-Learner       | 两个独立模型分别拟合 treatment/control 组 |
| X-Learner       | CausalML 实现的元学习方法 |
| Uplift RF       | 基于树的 uplift 分裂（CausalML） |

| 评估方式        | 描述 |
|----------------|------|
| Qini 曲线       | 业界标准的 uplift 效果可视化工具 |
| Uplift@K       | 模拟只投前K%高响应用户的收益增益 |
| ROI 模拟        | 模拟真实策略投放，分析覆盖率与收益关系 |

## 数据说明

详见：`data/realistic_sample_data_description.md`

数据包含真实广告平台导出的行为数据（脱敏模拟），字段覆盖：
- 用户人口属性、设备、活跃行为
- treatment/control 标记
- 实际转化与转化价值
- 广告渠道与素材标识

## 商业价值与应用场景

- 精准广告投放：将预算集中在“被广告影响”的关键人群上
- 多渠道分配优化：量化 Facebook/Google/Email 等渠道的真实 uplift 效果
- 新用户 vs 老用户定向：对不同生命周期用户群做定向决策
- ROI 提升模拟：协助市场团队设计预算上限与策略覆盖面

## 依赖环境（requirements.txt）

```txt
pandas
numpy
scikit-learn
xgboost
lightgbm
matplotlib
seaborn
causalml
pyyaml
joblib
```

## TODO / 可扩展方向

- 支持 D-Learner, Doubly Robust 等算法
- 支持时间序列建模与广告冷启动问题
- Streamlit/Dash 前端可视化部署
