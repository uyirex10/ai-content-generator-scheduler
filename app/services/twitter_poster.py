import time
from app.core.logger import get_logger

logger = get_logger("twitter_poster")


class TwitterPoster:
    def __init__(self, max_retries=3, delay=2):
        self.max_retries = max_retries
        self.delay = delay

    def post(self, post) -> bool:
        """
        Attempts to post content with retry logic.
        """

        for attempt in range(1, self.max_retries + 1):
            try:
                logger.info(f"Posting content ID {post['id']} (Attempt {attempt})")

                time.sleep(1)

                logger.info(f"Post {post['id']} successful")

                return True

            except Exception as e:
                logger.error(f"Attempt {attempt} failed: {e}")
                time.sleep(self.delay)

        logger.warning(f"Post {post['id']} failed after {self.max_retries} attempts")
        return False