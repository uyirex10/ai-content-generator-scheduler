from app.db.connection import get_connection
from app.core.logger import get_logger
from psycopg2.extras import RealDictCursor

logger = get_logger("repository")


class ContentRepository:

    def save_content(self, text, platform, status="draft"):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO content (text, platform, status)
                VALUES (%s, %s, %s)
                RETURNING id;
            """, (text, platform, status))

            content_id = cursor.fetchone()[0]
            conn.commit()

            logger.info(f"Content saved with ID {content_id}")

            return content_id

        except Exception as e:
            logger.error(f"Error saving content: {e}")
            conn.rollback()
            return None

        finally:
            cursor.close()
            conn.close()

    def schedule_content(self, content_id, publish_time):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                INSERT INTO schedule (content_id, publish_time)
                VALUES (%s, %s)
            """, (content_id, publish_time))

            conn.commit()
            logger.info(f"Content {content_id} scheduled for {publish_time}")

        except Exception as e:
            logger.error(f"Error scheduling content {content_id}: {e}")
            conn.rollback()

        finally:
            cursor.close()
            conn.close()

    def get_scheduled_content(self):
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        try:
            cursor.execute("""
                SELECT c.id, c.text, c.platform, s.publish_time
                FROM content c
                JOIN schedule s ON c.id = s.content_id
                WHERE c.status = 'scheduled'
                AND s.publish_time <= NOW()
                LIMIT 50;
            """)

            posts = cursor.fetchall()

            logger.info(f"Fetched {len(posts)} scheduled posts")

            return posts

        except Exception as e:
            logger.error(f"Error fetching scheduled content: {e}")
            return []

        finally:
            cursor.close()
            conn.close()

    def update_status(self, content_id, status):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute("""
                UPDATE content SET status = %s WHERE id = %s
            """, (status, content_id))

            conn.commit()
            logger.info(f"Updated content {content_id} to {status}")

        except Exception as e:
            logger.error(f"Error updating status for {content_id}: {e}")
            conn.rollback()

        finally:
            cursor.close()
            conn.close()