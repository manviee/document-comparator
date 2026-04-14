print("config_loader imported")

import yaml
import os

def load_config():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, "config", "settings.yaml")

    print("Loading config from:", config_path)   

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
        print("CONFIG:", config)                
        return config