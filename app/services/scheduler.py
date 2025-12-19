import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.date import DateTrigger

from app.services.magic_formula import calculate_magic_formula
from app.services.linkedin_cache import update_linkedin_cache

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()

def start_scheduler():
    if scheduler.running:
        logger.info("Scheduler already running. Skipping start.")
        return

    logger.info("🟦 Adding Jobs...")

    # Magic Formula refresh (every 6 hours)
    scheduler.add_job(
        calculate_magic_formula,
        trigger=IntervalTrigger(hours=6),
        id="refresh_magic_formula",
        replace_existing=True
    )

    # LinkedIn refresh (every 12 hours)
    scheduler.add_job(
        update_linkedin_cache,
        trigger=IntervalTrigger(hours=12),
        id="refresh_linkedin_posts",
        replace_existing=True
    )

    # ⭐ Run once immediately at startup for posts
    scheduler.add_job(
        update_linkedin_cache,
        trigger=DateTrigger(),  
        id="initial_linkedin_cache",
        replace_existing=True
    )

    # ⭐ Run once immediately at startup for Magicformula
    scheduler.add_job(
    calculate_magic_formula,
    trigger=DateTrigger(),
    id="initial_magic_formula",
    replace_existing=True
    )


    scheduler.start()
    logger.info("🟢 Background scheduler started.")
