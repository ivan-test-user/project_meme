class CheckGetAllMems():


    def check_get_all_memes(self, response):
        assert response.status_code == 200, (
            f"Expected status code 200, but got {response.status_code}"
        )
        assert isinstance(response.json(), dict), (
            f"Expected response to be a list, but got {type(response.json())}"
        )
