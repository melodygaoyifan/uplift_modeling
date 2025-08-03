import pandas as pd
from causalml.inference.meta import BaseXClassifier
from causalml.inference.tree import UpliftRandomForestClassifier
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
import numpy as np

def train_uplift_models(X, treatment, y):
    """
    Train multiple uplift models and return model instances and uplift score dictionaries.

    Returns:
        model_dict: Dictionary of model instances.
        uplift_score_dict: Dictionary of uplift score DataFrames for each model.
    """
    model_dict = {}
    uplift_score_dict = {}

    # Split data into training and validation sets
    X_train, X_val, trt_train, trt_val, y_train, y_val = train_test_split(
        X, treatment, y, test_size=0.3, random_state=42
    )

    # T-Learner
    clf_t0 = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    clf_t1 = XGBClassifier(use_label_encoder=False, eval_metric='logloss')

    clf_t0.fit(X_train[trt_train == 0], y_train[trt_train == 0])
    clf_t1.fit(X_train[trt_train == 1], y_train[trt_train == 1])

    uplift_t = clf_t1.predict_proba(X_val)[:, 1] - clf_t0.predict_proba(X_val)[:, 1]

    model_dict['T-Learner'] = (clf_t0, clf_t1)
    uplift_score_dict['T-Learner'] = pd.DataFrame({'uplift': uplift_t})

    # X-Learner
    xlearner = BaseXClassifier(
    control_outcome_learner=XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
    treatment_outcome_learner=XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
    control_effect_learner=XGBRegressor(),
    treatment_effect_learner=XGBRegressor(),
    control_name=0
)
    xlearner.fit(X_train, treatment=trt_train, y=y_train)
    uplift_x = np.ravel(xlearner.predict(X_val))

    model_dict['X-Learner'] = xlearner
    uplift_score_dict['X-Learner'] = pd.DataFrame({'uplift': uplift_x})

    """
    # Uplift Random Forest
    urf = UpliftRandomForestClassifier(control_name=0, n_estimators=100, max_depth=5)
    urf.fit(X_train, treatment=trt_train, y=y_train)
    uplift_rf = urf.predict(X_val)

    model_dict['Uplift RF'] = urf
    uplift_score_dict['Uplift RF'] = pd.DataFrame({'uplift': uplift_rf})
    """

    return model_dict, uplift_score_dict