from app.services.base_poster import BasePoster
from app.core.logger import get_logger

logger = get_logger("linkedin_poster")


class LinkedInPoster(BasePoster):
    def post(self, post):
        logger.info(f"Simulating LinkedIn post for {post['id']}")
        return True