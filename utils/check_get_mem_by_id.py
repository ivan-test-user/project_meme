class CheckMemById:

    def check_get_mem_by_id(self, response, mem_id):
        assert response.status_code == 200, (
            f"Expected status code 200, but got {response.status_code}"
        )
        assert int(response.json().get("id")) == int(mem_id), (
            f"Expected id to be '{mem_id}', but got '{response.json().get('id')}'"
        )


    def check_get_mem_by_invalid_id(self, response):
        assert response.status_code == 404, (
            f"Expected status code 404, but got {response.status_code}"
        )
