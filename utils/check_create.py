class CheckerCreate:

    def check_create_meme(self, response, text, url, tags, info):
        assert response.status_code == 200, (
            f"Expected status code 200, but got {response.status_code}"
        )
        assert response.json().get("id") is not None, "Response JSON does not contain 'id'"
        assert response.json().get("text") == text, (
            f"Expected text to be '{text}', but got '{response.json().get('text')}'"
        )
        assert response.json().get("url") == url, (
            f"Expected url to be '{url}', but got '{response.json().get('url')}'"
        )
        assert response.json().get("tags") == tags, (
            f"Expected tags to be '{tags}', but got '{response.json().get('tags')}'"
        )
        assert response.json().get("info") == info, (
            f"Expected info to be '{info}', but got '{response.json().get('info')}'"
        )
    

    def check_create_meme_negative(self, response):
        assert int(response.status_code) == int(400), (
            f"Expected status code 400, but got {response.status_code}"
        )