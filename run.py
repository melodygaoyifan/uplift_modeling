import pandas as pd
from src.data_preprocessing import preprocess_data
from src.uplift_models import train_uplift_models
from src.evaluation import evaluate_uplift
from src.strategy_simulator import simulate_strategy
from src.utils import log_message, load_config

def main(config_path="configs/model_config.yaml"):
    log_message("Starting Uplift Modeling Pipeline")

    # Load config
    config = load_config(config_path)
    data_path = config.get("data_path", "data/realistic_sample_data.csv")
    model_name = config.get("model_to_simulate", "X-Learner")

    # Load data
    log_message(f"Loading data from: {data_path}")
    df = pd.read_csv(data_path)

    # Preprocess data
    log_message("Running data preprocessing")
    X, treatment, y = preprocess_data(df)

    # Train models
    log_message("Training uplift models")
    model_dict, uplift_score_dict = train_uplift_models(X, treatment, y)

    # Evaluate models
    log_message("Evaluating models")
    # evaluate_uplift(y, treatment, uplift_score_dict)

    # Simulate strategy
    log_message(f"Running strategy simulation for model: {model_name}")
    simulate_strategy(
        uplift_score_dict[model_name],
        treatment,
        y,
        conversion_value=df["conversion_value"] if "conversion_value" in df.columns else None
    )

    log_message("Pipeline finished")

if __name__ == "__main__":
    main()
