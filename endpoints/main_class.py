class MainApi:
    BASE_URL = "http://memesapi.course.qa-practice.com"

    def __init__(self, token=None):
        self.headers = {
            "Content-Type": "application/json",
        }
        if token:
            self.headers["Authorization"] = token
