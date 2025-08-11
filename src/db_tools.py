"""
DB Tools
"""
from sqlalchemy import text, Engine

def execute_text(engine: Engine, sql_text: str):
    """
    :param engine: Connection Engine
    :param sql_text: SQL to be executed
    """
    with engine.begin() as conn:  
        result_proxy = conn.execute(text(sql_text))

        if result_proxy.returns_rows:
            result = result_proxy.fetchall()
            return result
        else:
            return None

    return result

def get_create_table_sql(engine, schema_name, table_name):
    sql = """
    SELECT
      'CREATE TABLE ' || n.nspname || '.' || c.relname || E' (\n' ||
      array_to_string(
        array_agg(
          '    ' || a.attname || ' ' || pg_catalog.format_type(a.atttypid, a.atttypmod) ||
          CASE WHEN a.attnotnull THEN ' NOT NULL' ELSE '' END
          ORDER BY a.attnum
        ), E',\n'
      ) || E'\n);' AS create_table_sql
    FROM pg_class c
    JOIN pg_namespace n ON n.oid = c.relnamespace
    JOIN pg_attribute a ON a.attrelid = c.oid
    WHERE c.relname = :table_name
      AND n.nspname = :schema_name
      AND a.attnum > 0
      AND NOT a.attisdropped
    GROUP BY n.nspname, c.relname;
    """

    with engine.connect() as conn:
        result = conn.execute(text(sql), {'schema_name': schema_name, 'table_name': table_name}).fetchone()
        return result[0] if result else None
