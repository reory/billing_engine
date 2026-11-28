# Create the RQ worker script which will wait for jobs.
# run the script - rq worker (run in a separate terminal)

import redis
from rq import Worker, Queue

listen = ["default"]

redis_conn = redis.Redis()

if __name__ == "__main__":
    worker = Worker(
        [Queue(name, connection=redis_conn) for name in listen],
        connection=redis_conn,
    )
    worker.work()
