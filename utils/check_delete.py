class CheckDelete:

    def check_delete_meme(self, response, mem_id):
        assert response.status_code == 200, (
            f"Expected status code 200, but got {response.status_code}"
        )
        assert response.text == f"Meme with id {mem_id} successfully deleted", (
            f"Expected response 'Meme with id {{mem_id}} successfully deleted', but got '{response.text}'"
        )
