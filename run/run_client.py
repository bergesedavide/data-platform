import yaml
from data_platform.core.engine import run_pipeline

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)
    
if __name__ == "__main__":
    config = load_config("clients/client_demo/client_demo_config.yaml")
    run_pipeline(config)