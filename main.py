from app.ai.client import OllamaClient
from app.templates.twitter import TWITTER_THREAD_TEMPLATE
from app.db.repository import ContentRepository
from app.scheduler.scheduler import ContentScheduler
from app.services.twitter_poster import TwitterPoster
from app.core.logger import get_logger
from datetime import datetime, timedelta
import time

logger = get_logger("main")

def generate_and_schedule():
    """
    Step 1: Generate multiple content variations (A/B testing)
    Step 2: Save each variation
    Step 3: Schedule all variations
    """

    ai_client = OllamaClient()
    repo = ContentRepository()

    logger.info("Starting A/B content generation")

    prompt = TWITTER_THREAD_TEMPLATE.format(topic="AI for business")

    variations = []
    NUM_VARIATIONS = 2  # Keep small (2–3 max)

    # A/B TESTING: Generate multiple variations
    for i in range(NUM_VARIATIONS):
        logger.info(f"Generating variation {i + 1}")

        content = ai_client.generate(prompt)

        if content:
            variations.append(content)
            logger.info(f"Variation {i + 1} generated successfully")
        else:
            logger.warning(f"Variation {i + 1} failed")

    # If all variations failed → stop
    if not variations:
        logger.error("All variations failed. Aborting scheduling.")
        return

    # Schedule all variations at same time
    publish_time = datetime.now() + timedelta(minutes=1)

    for idx, content in enumerate(variations, start=1):
        content_id = repo.save_content(content, "twitter", status="scheduled")

        if not content_id:
            logger.error(f"Failed to save variation {idx}")
            continue

        repo.schedule_content(content_id, publish_time)

        logger.info(
            f"Scheduled variation {idx} (Content ID: {content_id}) at {publish_time}"
        )


def start_system():
    """
    Start scheduler system
    """
    repo = ContentRepository()
    poster = TwitterPoster()

    scheduler = ContentScheduler(repo, poster)
    scheduler.start()

    logger.info("Scheduler started")


if __name__ == "__main__":
    generate_and_schedule()
    start_system()

    # Keep app alive safely
    while True:
        time.sleep(5)