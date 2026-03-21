class CheckPutMem:


    def check_put_meme(self, response, mem_id, text=None, url=None, tags=None, info=None):
        assert response.status_code == 200, (
            f"Expected status code 200, but got {response.status_code}"
        )
        assert int(response.json().get("id")) == int(mem_id), (
            f"Expected id to be '{mem_id}', but got '{response.json().get('id')}'"
        )
        if text is not None:
            assert response.json().get("text") == text, (
                f"Expected text to be '{text}', but got '{response.json().get('text')}'"
            )
        if url is not None:
            assert response.json().get("url") == url, (
                f"Expected url to be '{url}', but got '{response.json().get('url')}'"
            )
        if tags is not None:
            assert response.json().get("tags") == tags, (
                f"Expected tags to be '{tags}', but got '{response.json().get('tags')}'"
            )
        if info is not None:
            assert response.json().get("info") == info, (
                f"Expected info to be '{info}', but got '{response.json().get('info')}'"
            )
        
    
    def check_put_meme_negative(self, response):
        assert int(response.status_code) == int(400), (
            f"Expected status code 400, but got {response.status_code}"
        )
