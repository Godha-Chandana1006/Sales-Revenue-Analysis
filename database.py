
import sqlite3

def save_to_database(df):
    connection = sqlite3.connect("sales_data.db")

    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()


def get_database_info():
    connection = sqlite3.connect("sales_data.db")

    result = connection.execute(
        "SELECT COUNT(*) FROM sales"
    ).fetchone()

    connection.close()

    return result[0]
