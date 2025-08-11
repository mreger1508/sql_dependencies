"""
Main program
"""
from src.config_reader import read_yaml
from src.db_connection import create_connection
from src.db_tools import get_create_table_sql

# read configuration
CONFIG = "config/config.yaml"
ENV = "config/env.yaml"

config = read_yaml(yaml_path=CONFIG)
env = read_yaml(yaml_path=ENV)

# create database connection
con_engine = create_connection(env=env)

# Execute statement
tablename = config["dataset_to_be_dropped"]["table"]
schema = config["dataset_to_be_dropped"]["schema"]
result = get_create_table_sql(engine=con_engine, schema_name=schema, table_name=tablename)

print(result)
