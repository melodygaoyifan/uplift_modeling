import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

def preprocess_data(df):
    """
    对广告曝光数据进行预处理，包括：
    - 缺失值处理
    - 类别变量编码
    - 特征与标签提取
    """
    # 替换 null 时间戳为缺失标记
    df = df.copy()
    df["exposure_time"] = df["exposure_time"].notnull().astype(int)

    # 目标变量和处理标志
    y = df["conversion"]
    treatment = df["treatment"]

    # 删除无关列
    drop_cols = ["user_id", "conversion", "treatment", "conversion_value", "ad_id"]
    X = df.drop(columns=drop_cols)

    # 独热编码（分类变量）
    cat_cols = X.select_dtypes(include="object").columns.tolist()
    num_cols = X.select_dtypes(include=["int", "float", "bool"]).columns.tolist()

    ohe = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    X_cat = ohe.fit_transform(X[cat_cols])
    X_cat_df = pd.DataFrame(X_cat, columns=ohe.get_feature_names_out(cat_cols))

    # 数值变量处理（可加缺失填充/缩放等）
    imp = SimpleImputer(strategy="mean")
    X_num_df = pd.DataFrame(imp.fit_transform(X[num_cols]), columns=num_cols)

    # 拼接结果
    X_final = pd.concat([X_num_df.reset_index(drop=True), X_cat_df.reset_index(drop=True)], axis=1)

    return X_final, treatment, y
