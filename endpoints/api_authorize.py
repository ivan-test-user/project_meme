import requests
from endpoints.main_class import MainApi


class AuthorizeApi(MainApi):

    def get_token(self, name):
        body = {
            "name": name
        }
        response = requests.post(
            f"{self.BASE_URL}/authorize", json=body, headers=self.headers
        )
        return response.json().get("token")


    # возможно это лишний метод, в тестах вряд ли пригодится
    def check_authorization(self, token, name):
        response = requests.get(
            f"{MainApi.BASE_URL}/authorize/{token}", headers={"Authorization": token}
        )

        assert response.status_code == 200, (
            f"Authorization failed with status code {response.status_code}"
        )
        assert response.text == f"Token is alive. Username is {name}", (
            f"Expected response 'Token is alive. Username is {name}', but got '{response.text}'"
        )


