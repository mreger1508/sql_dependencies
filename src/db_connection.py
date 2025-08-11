"""
Database functions
"""
from sqlalchemy import create_engine, Engine

def create_connection(env: dict) -> Engine:
    """
    Create db connection object.
    :param env: Dictionary with connection params
    """
    username = env['username']
    password = env['password']
    host = env['host']
    port = env['port']
    database = env['database']
    url = f"postgresql://{username}:{password}@{host}:{port}/{database}"

    con_engine = create_engine(url)

    return con_engine
