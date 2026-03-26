import pytest
import allure
from utils.checker import Checker


TEST_DATA = {
    "text": "бу, испугался?",
    "url": "https://i.pinimg.com/600x315/c2/2a/ff/c22aff2537d8902bb855562abbc1ffaa.jpg",
    "tags": ["cat", "funny", "scary", "animal"],
    "info": 
    {"animal": [{"cat_name": "Barsik", "last_name": "Barsikovich"}],
    "color_pictures": [{"main_color": "blue", "second_color": "grey"}]}
}

@allure.feature("Create Meme")
@allure.story("Create a new meme with valid data")
@pytest.mark.parametrize(
    "text, url, tags, info",
    [
        (
            TEST_DATA["text"],
            TEST_DATA["url"],
            TEST_DATA["tags"],
            TEST_DATA["info"],
        )
    ],
)
def test_create_meme(create_meme, text, url, tags, info):
    response, mem_id = create_meme.create_mem_api(text=text, url=url, tags=tags, info=info)
    Checker().check_status(response, 200)
    Checker().check_json_fields(response, {
        "id": mem_id,
        "text": text,
        "url": url,
        "tags": tags,
        "info": info
    })


TEST_DADA_NEGATIVE = {
    "text": "test negative",
    "url": "invalid.url",
    "tags": "not_a_list",
    "info": "not_a_dict"
}

@allure.feature("Create Meme")
@allure.story("Create a new meme with invalid data")
@pytest.mark.parametrize(
    "text, url, tags, info",
    [
        (
            TEST_DADA_NEGATIVE["text"],
            TEST_DADA_NEGATIVE["url"],
            TEST_DADA_NEGATIVE["tags"],
            TEST_DADA_NEGATIVE["info"],
        )
    ],
)
def test_create_meme_negative(create_meme, text, url, tags, info):
    response, mem_id = create_meme.create_mem_api(
        text=text, url=url, tags=tags, info=info
    )
    Checker().check_status(response, 400)


@allure.feature("Create Meme")
@allure.story("Try to create a meme with invalid token")
def test_create_meme_invalid_token(create_meme_invalid_token):
    response, mem_id = create_meme_invalid_token.create_mem_api(
        text="test with invalid token",
        url="https://example.com/image.jpg",
        tags=["test"],
        info={"key": "value"}
    )
    Checker().check_status(response, 401)
