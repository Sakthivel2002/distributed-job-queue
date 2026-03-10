from .celery_app import celery_app
import time
import random
from datetime import datetime


@celery_app.task(bind=True, max_retries=3, default_retry_delay=5, time_limit=15)
def process_data(self, value):

    start_time = datetime.utcnow()

    try:

        total_steps = 5

        for step in range(total_steps):

            time.sleep(1)

            self.update_state(
                state="PROGRESS",
                meta={
                    "current": step + 1,
                    "total": total_steps
                }
            )

        result = value * 2

        end_time = datetime.utcnow()

        return {
            "priority": "default",
            "input": value,
            "output": result,
            "status": "completed",
            "execution_time": str(end_time - start_time)
        }

    except Exception as exc:

        retry_delay = 2 ** self.request.retries

        raise self.retry(exc=exc, countdown=retry_delay)


@celery_app.task(bind=True)
def process_data_high(self, value):

    time.sleep(2)

    return {
        "priority": "high",
        "input": value,
        "output": value * 3
    }


@celery_app.task(bind=True)
def process_data_low(self, value):

    time.sleep(10)

    return {
        "priority": "low",
        "input": value,
        "output": value * 2
    }