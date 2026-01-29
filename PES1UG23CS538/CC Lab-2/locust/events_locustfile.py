from locust import HttpUser, task

class EventsUser(HttpUser):

    @task
    def view_events(self):
        self.client.get("/events", params={"user": "locust_user"})
