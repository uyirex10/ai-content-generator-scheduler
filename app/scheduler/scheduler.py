from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

from app.analytics.service import AnalyticsService
from app.core.logger import get_logger

logger = get_logger("scheduler")


class ContentScheduler:
    def __init__(self, repository, poster):
        self.repo = repository
        self.poster = poster
        self.scheduler = BackgroundScheduler()
        self.analytics = AnalyticsService()

    def start(self):

        logger.info("Starting scheduler...")

        self.scheduler.add_job(self.run, 'interval', seconds=60)
        self.scheduler.start()

    def run(self):

        logger.info(f"Checking posts at {datetime.now()}")

        try:
            posts = self.repo.get_scheduled_content()

            logger.info(f"Found {len(posts)} posts to process")

            for post in posts:
                self.process_post(post)

        except Exception as e:
            logger.error(f"Scheduler run failed: {e}")

    def process_post(self, post):
        logger.info(f"Processing post ID: {post['id']}")

        try:
            success = self.poster.post(post)

            if success:
                self.repo.update_status(post["id"], "posted")
                logger.info(f"Post {post['id']} successfully posted")

                # ✅ create analytics record
                self.analytics.create_initial_record(post["id"])

            else:
                self.repo.update_status(post["id"], "failed")
                logger.warning(f"Post {post['id']} failed after retries")

        except Exception as e:
            logger.error(f"Error processing post {post['id']}: {e}")
            self.repo.update_status(post["id"], "failed")