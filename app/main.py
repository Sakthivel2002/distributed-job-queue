from fastapi import FastAPI
from app.tasks import process_data, process_data_high, process_data_low
from celery.result import AsyncResult
from app.celery_app import celery_app
from pydantic import BaseModel

app = FastAPI()

class JobRequest(BaseModel):
    value: int
    priority: str = "default"


@app.post("/submit-job")
def submit_job(job: JobRequest):

    if job.priority == "high":
        task = process_data_high.delay(job.value)

    elif job.priority == "low":
        task = process_data_low.delay(job.value)

    else:
        task = process_data.delay(job.value)

    return {
        "task_id": task.id,
        "priority": job.priority,
        "status": "submitted"
    }


@app.get("/job-status/{task_id}")
def job_status(task_id: str):

    result = AsyncResult(task_id, app=celery_app)

    response = {
        "task_id": task_id,
        "status": result.status
    }

    if result.status == "PROGRESS":
        response["progress"] = result.info

    elif result.status == "SUCCESS":
        response["result"] = result.result

    elif result.status == "FAILURE":
        response["error"] = str(result.result)

    return response