import requests
from endpoints.main_class import MainApi


class DeleteMemeApi(MainApi):

    def delete_mem_api(self, mem_id):
        self.response = requests.delete(
            f"{self.BASE_URL}/meme/{mem_id}", headers=self.headers
        )
        print(self.response.text)
        return self.response
