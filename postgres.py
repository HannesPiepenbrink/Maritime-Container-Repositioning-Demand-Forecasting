import pandas as pd
from sqlalchemy import create_engine, text, bindparam
from typing import Optional


class Connector:
    def __init__(self):
        # Store values as instance variables
        self.DB_HOST = "*****"
        self.DB_NAME = "*****"
        self.DB_USER = "*****"
        self.DB_PASSWORD = "*****"
        self.engine = self.create_engine()

    def create_engine(self):
        engine = create_engine(
            f"postgresql+psycopg2://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}/{self.DB_NAME}"
        )
        return engine

    def reorder_id(self, table_name: str = None):
        if table_name == None:
            print("No table name set")
        else:
            query = f"""
                        WITH ordered AS (
                            SELECT ctid,
                                ROW_NUMBER() OVER (
                                    ORDER BY 
                                        model,
                                        timestamp_yyyy_mm_dd_hh_mm,
                                        CASE WHEN action1 = 'Zündung aus' THEN 0 ELSE 1 END,
                                        ctid
                                ) AS new_id
                            FROM {table_name}
                        )
                        UPDATE {table_name} t
                        SET id = o.new_id
                        FROM ordered o
                        WHERE t.ctid = o.ctid;
            """

            with self.engine.connect() as conn:
                conn.execute(text(query))
                conn.commit()

    def set_new_id(self, table_name: str = None):
        # When current id column has                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         oooooooooooooooooooooooooooooooooooooooooooooooooooooooooonly null values
        if table_name == None:
            print("No table name set")
        else:
            query = f"""WITH ordered AS (
                            SELECT
                                ctid,
                                ROW_NUMBER() OVER (
                                ORDER BY
                                    model ASC,
                                    timestamp_yyyy_mm_dd_hh_mm ASC,
                                    CASE WHEN action1 = 'Zündung aus' THEN 0 ELSE 1 END,
                                    id NULLS LAST,       -- extra stable tie-breaker (optional)
                                    ctid                 -- final tie-breaker (optional)
                                ) AS new_id
                            FROM {table_name}
                            )
                            UPDATE {table_name} AS t
                            SET id = o.new_id
                            FROM ordered o
                            WHERE t.ctid = o.ctid;"""

            with self.engine.connect() as conn:
                conn.execute(text(query))
                conn.commit()

    def alter_table(self, query: str):
        with self.engine.connect() as conn:
            conn.execute(text(query))
            conn.commit()  # Needed to persist changes

    def fetch_table_to_df(self, query, params=None):
        df = pd.read_sql_query(query, self.engine, params=params)
        return df

    def append_df_to_table(self, df, table_name: str):
        df.to_sql(
            table_name,
            self.engine,
            if_exists="append",  # or "replace" to drop/recreate
            index=False,
            method="multi",  # batches inserts
            schema="public",
            chunksize=1000,
        )

    def fetch_trip_ids(self, table_name: str):
        """Query the source table and return all rows with location data."""
        query = f'SELECT DISTINCT(trip_id) FROM "{table_name}";'
        trip_ids = pd.read_sql_query(query, self.engine)
        return trip_ids["trip_id"].values

    def set_by_id(
        self, table_name: str = None, clmn_name: str = None, value=None, id: int = None
    ):
        if table_name == None or clmn_name == None or value == None or id == None:
            print("Missing information for the defined query.")
        else:
            query = f"UPDATE {table_name} SET {clmn_name} = :value WHERE id = :id"
            with self.engine.connect() as conn:
                conn.execute(text(query), parameters=({"value": value, "id": id}))
                conn.commit()  # Needed to persist changes

    def fetch_by_ids(self, ids: list):
        query = text(
            "SELECT * FROM base_data_set WHERE id IN :ids ORDER BY id"
        ).bindparams(bindparam("ids", expanding=True))

        df = pd.read_sql_query(query, self.engine, params={"ids": ids})
        return df
