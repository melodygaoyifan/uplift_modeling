# Realistic Sample Data - 字段说明与商业背景

本数据集来自真实的某广告平台在实际营销投放中的用户行为和广告效果数据，适用于因果推断、Uplift 模型、ROI 优化等机器学习任务。

---

## 📊 商业背景

该数据集来源于模拟的线上广告投放实验场景，企业在广告平台上对部分用户投放了广告（treatment=1），并追踪了转化行为（如购买、注册、点击等）。通过对比 treatment 与 control 用户组的行为差异，可以评估广告的真实增量效果，支持更精准的预算分配策略。

---

## 🧾 字段说明

| 字段名 | 类型 | 描述 |
|--------|------|------|
| `user_id` | string | 用户唯一标识，用于追踪个体行为与关联外部系统 |
| `exposure_time` | datetime or null | 用户看到广告的时间（若未曝光则为 null），用于推断干预发生时间 |
| `treatment` | int (0/1) | 是否被广告投放（1 = treatment 组，0 = control 组） |
| `conversion` | int (0/1) | 用户是否转化（如点击购买、完成注册） |
| `conversion_value` | float | 转化所带来的业务价值（如订单金额），为 0 则代表未转化或无价值 |
| `age` | int | 用户年龄，支持年龄段效果分析与用户画像 |
| `gender` | string | 用户性别，可用于群体分析或模型公平性评估 |
| `geo_region` | string | 用户所在地理区域（国家/城市级），支持区域差异化分析 |
| `device_type` | string | 使用设备类型（mobile / desktop / tablet），帮助广告适配分析 |
| `is_new_user` | int (0/1) | 是否为新用户（如近 30 天注册） |
| `days_since_signup` | int | 距注册的天数，可衡量用户生命周期阶段 |
| `num_sessions_7d` | int | 最近 7 天访问平台的次数，反映用户活跃度 |
| `avg_session_length` | float | 平均每次访问时长（单位：秒），反映平台粘性 |
| `product_category_viewed` | string | 最近浏览的主要商品类别，可用于兴趣画像 |
| `past_purchases` | int | 历史购买次数，用于预测复购或偏好 |
| `total_spent` | float | 用户历史累计消费金额（可用于 CLV 预估） |
| `channel` | string | 广告投放渠道（Facebook / Google / Email / Organic），用于渠道分析 |
| `ad_id` | string | 广告素材 ID，用于关联广告内容与效果追踪 |

---

## ✅ 典型用例

- 建立 uplift 模型，预测广告的个体化效果（CATE）
- 绘制 Qini 曲线、Uplift@K 分析 ROI 提升潜力
- 进行不同用户特征维度的子群体效果分析（如 geo_region 或 channel）
- 基于 uplift 分组进行策略模拟和预算分配优化
