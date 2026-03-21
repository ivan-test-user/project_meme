import requests
from endpoints.main_class import MainApi


class PutMemeApi(MainApi):

    def put_mem_api(
            self,
            mem_id,
            text="text from api",
            url="url from api",
            tags="['tag_from_api']",
            info={"key_from_api": "value_from_api"}
        ):
        body = {"id": mem_id}
        if text is not None:
            body["text"] = text
        if url is not None:
            body["url"] = url
        if tags is not None:
            body["tags"] = tags
        if info is not None:
            body["info"] = info

        self.response = requests.put(
            f"{self.BASE_URL}/meme/{mem_id}", json=body, headers=self.headers
        )
        if self.response.status_code != 200:
            print(f"Error: {self.response.status_code} - {self.response.text}")
        return self.response
