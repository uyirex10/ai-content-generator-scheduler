from app.db.connection import get_connection
from app.core.logger import get_logger
import random

logger = get_logger("analytics")


class AnalyticsService:

    def create_initial_record(self, content_id: int):
        """
        Create analytics record right after posting.
        """
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO analytics (content_id, likes, comments, impressions)
                VALUES (%s, %s, %s, %s)
            """, (content_id, 0, 0, 0))

            conn.commit()
            logger.info(f"Initialized analytics for content {content_id}")

        except Exception as e:
            logger.error(f"Error initializing analytics for {content_id}: {e}")
            conn.rollback()

        finally:
            cursor.close()
            conn.close()

    def update_metrics(self, content_id: int):

        # Simulated metrics (replace with real API later)
        likes = random.randint(0, 100)
        comments = random.randint(0, 50)
        impressions = random.randint(100, 1000)

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                UPDATE analytics
                SET likes = %s, comments = %s, impressions = %s
                WHERE content_id = %s
            """, (likes, comments, impressions, content_id))

            conn.commit()
            logger.info(f"Updated analytics for {content_id}")

        except Exception as e:
            logger.error(f"Error updating analytics for {content_id}: {e}")
            conn.rollback()

        finally:
            cursor.close()
            conn.close()