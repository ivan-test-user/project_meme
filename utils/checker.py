class Checker:


    @staticmethod
    def check_status(response, expected_status):
        if response.status_code >= 500:
            print(
                f"Server error, {response.status_code}, Response: {response.text[:500]}"
            )
        assert int(response.status_code) == int(expected_status), (
            f'Expected status code {expected_status}, '
            f'but got {response.status_code}'
        )


    @staticmethod
    def check_json_fields(response, expected_fields):
        json_data = response.json()

        for field_name, expected_value in expected_fields.items():
            actual_value = json_data.get(field_name)

            if isinstance(expected_value, int) and isinstance(actual_value, str):
                actual_value = int(actual_value)
            
            assert actual_value == expected_value, (
                f"Field '{field_name}': expected {expected_value}, "
                f"but got {actual_value}"
            )


    @staticmethod
    def check_text(response, expected_substring):
        actual_text = response.text.strip()
        assert expected_substring in actual_text, (
            f"Expected substring '{expected_substring}' not found in response text.\n"
            f"Actual response:\n{actual_text[:600]}"
        )


    @staticmethod
    def check_json_type(response, expected_type):
        json_data = response.json()
        assert isinstance(json_data, expected_type), (
            f"Expected response type {expected_type.__name__}, "
            f"but got {type(json_data).__name__}"
        )


    @staticmethod
    def check_json_dict(response):
        json_data = response.json()
        assert isinstance(json_data, dict), (
            f"Expected response type dict, but got {type(json_data).__name__}"
        )
        memes = json_data.get("data")
        assert isinstance(memes, list), (f"Expected 'data' to be list, got {type(memes)}")
        assert len(memes) > 0, "Meme list is empty"

        first_meme = memes[0]
        meme_id = first_meme.get("id")

        assert meme_id is not None, "Meme ID is None"
