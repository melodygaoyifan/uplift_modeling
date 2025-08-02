import pandas as pd
from causalml.inference.meta import BaseXClassifier, BaseTClassifier
from causalml.inference.tree import UpliftRandomForestClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split

def train_uplift_models(X, treatment, y):
    """
    训练多种 Uplift 模型，并返回模型字典和 uplift 得分字典

    Returns:
        model_dict: 各模型实例
        uplift_score_dict: 每个模型的 uplift 估计值 DataFrame
    """
    model_dict = {}
    uplift_score_dict = {}

    # 使用训练集 + 验证集划分
    X_train, X_val, trt_train, trt_val, y_train, y_val = train_test_split(
        X, treatment, y, test_size=0.3, random_state=42
    )

    # T-Learner（两模型）
    clf_t0 = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    clf_t1 = XGBClassifier(use_label_encoder=False, eval_metric='logloss')

    clf_t0.fit(X_train[trt_train == 0], y_train[trt_train == 0])
    clf_t1.fit(X_train[trt_train == 1], y_train[trt_train == 1])

    uplift_t = clf_t1.predict_proba(X_val)[:, 1] - clf_t0.predict_proba(X_val)[:, 1]

    model_dict['T-Learner'] = (clf_t0, clf_t1)
    uplift_score_dict['T-Learner'] = pd.DataFrame({'uplift': uplift_t})

    # X-Learner（CausalML）
    xlearner = BaseXClassifier(learner=XGBClassifier(use_label_encoder=False, eval_metric='logloss'), control_name=0)
    xlearner.fit(X_train.values, treatment=trt_train.values, y=y_train.values)
    uplift_x = xlearner.predict(X_val.values)

    model_dict['X-Learner'] = xlearner
    uplift_score_dict['X-Learner'] = pd.DataFrame({'uplift': uplift_x})

    # Uplift Random Forest
    urf = UpliftRandomForestClassifier(control_name=0, n_estimators=100, max_depth=5)
    urf.fit(X_train.values, treatment=trt_train.values, y=y_train.values)
    uplift_rf = urf.predict(X_val.values)

    model_dict['Uplift RF'] = urf
    uplift_score_dict['Uplift RF'] = pd.DataFrame({'uplift': uplift_rf})

    return model_dict, uplift_score_dict
