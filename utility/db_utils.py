import sqlite3
from utility.logger import get_logger

logger = get_logger()

class DBUtils:

    def __init__(self):
        self.conn = sqlite3.connect("database/test.db")
        self.cursor = self.conn.cursor()

    def fetch_user_email(self, user_id):
        query = f"SELECT email FROM users WHERE id={user_id}"
        logger.info(f"Executing query: {query}")

        self.cursor.execute(query)
        result = self.cursor.fetchone()

        return result[0] if result else None

    def close(self):
        self.conn.close()