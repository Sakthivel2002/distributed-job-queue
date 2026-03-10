# Distributed Job Queue System

A distributed background task processing system built using FastAPI, Celery, and Redis.

## Features

- Asynchronous job submission API
- Priority task queues (high / default / low)
- Background worker processing
- Retry logic with exponential backoff
- Task execution time tracking
- Job status polling API

## Tech Stack

FastAPI  
Celery  
Redis

## Architecture

Client → FastAPI → Redis Queue → Celery Workers → Result Backend

## Running Locally

Start Redis

docker run -p 6379:6379 redis

Run API

uvicorn app.main:app --reload

Run worker

celery -A app.celery_app worker --loglevel=info --pool=solo

Submit Job

POST /submit-job

{
 "value": 100,
 "priority": "high"
}

Check Status

GET /job-status/{task_id}