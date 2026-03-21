import requests
from endpoints.main_class import MainApi


class GetAllMemesApi(MainApi):

    def get_all_mems_api(self):
        self.response = requests.get(
            f"{self.BASE_URL}/meme", headers=self.headers
        )
        return self.response
