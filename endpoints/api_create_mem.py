import requests
from endpoints.main_class import MainApi


class CreateMemeApi(MainApi):

    def create_mem_api(self, text="test text", url="www.google.com", tags=None, info=None):
        if tags is None:
            tags = ["test"]
        if info is None:
            info = {"key": "value"}

        body = {
            "text": text,
            "url": url,
            "tags": tags,
            "info": info,
        }
        self.response = requests.post(
            f"{self.BASE_URL}/meme", json=body, headers=self.headers
        )

        mem_id = None
        if self.response.status_code == 200:
            try:
                mem_id = self.response.json().get("id")
            except ValueError:
                mem_id = None

        return self.response, mem_id
