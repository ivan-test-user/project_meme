import requests
from endpoints.main_class import MainApi


class GetMemByIdApi(MainApi):

    def get_mem_by_id_api(self, mem_id):
        self.response = requests.get(
            f"{self.BASE_URL}/meme/{mem_id}", headers=self.headers
        )
        return self.response