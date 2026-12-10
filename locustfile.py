
from locust import HttpUser, task, between
import random
import os

VARIANT = os.getenv("VARIANT", "polling")

class CampusEatsUser(HttpUser):
    wait_time = between(2, 3)

    @task
    def check_order(self):
        order_id = f"ORD{random.randint(1, 50)}"

        if VARIANT == "polling":
            self.client.get(
                f"/status?order_id={order_id}",
                name="/status"
            )

        elif VARIANT == "sse":
            self.client.get(
                f"/stream?order_id={order_id}&events=3",
                name="/stream"
            )
