"""
Import configuration
"""
import yaml
from pathlib import Path

def read_yaml(yaml_path: Path) -> dict:
    """
    Read yaml file.
    :param yaml_path: Path to yaml file
    """
    with open(yaml_path, "r", encoding="UTF-8") as config_yaml:
        config = yaml.safe_load(config_yaml)

    return config
