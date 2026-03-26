from urllib3 import response
from utils.checker import Checker
import pytest
import allure


TEST_DATA = {
    "text": "да ты попробуй",
    "url": "https://otvet.imgsmail.ru/download/3235219_54fab1268a1933268687b6ed51087ed6_800.jpg",
    "tags": ["dog", "funny", "scary", "animal", "new_tag"],
    "info": 
    {"animal": [{"cat_name": "Pesikov", "last_name": "Pesikovich"}],
    "color_pictures": [{"main_color": "blue", "second_color": "grey"}],
    "new_info": [{"good": "yeah"}]}
}


@allure.feature("Update Meme")
@allure.story("Update an existing meme with valid data")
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
def test_put_mem(new_meme, put_meme, text, url, tags, info):
    response = put_meme.put_mem_api(
        mem_id=new_meme, text=text, url=url, tags=tags, info=info
    )
    Checker().check_status(response, 200)
    expected_fields = {
        "id": new_meme,
        "text": text,
        "url": url,
        "tags": tags,
        "info": info
    }
    Checker().check_json_fields(response, expected_fields)
    Checker().check_json_fields(response, {"id": new_meme})
    Checker().check_json_fields(response, {"text": text})
    Checker().check_json_fields(response, {"url": url})
    Checker().check_json_fields(response, {"tags": tags})
    Checker().check_json_fields(response, {"info": info})



TEST_DATA_NEGATIVE = {
    "text": "test negative",
    "url": "invalid.url",
    "tags": "not_a_list",
    "info": "not_a_dict"
}


@allure.feature("Update Meme")
@allure.story("Attempt to update a meme with invalid data")
@pytest.mark.parametrize(
    "text, url, tags, info",
    [
        (
            TEST_DATA_NEGATIVE["text"],
            TEST_DATA_NEGATIVE["url"],
            TEST_DATA_NEGATIVE["tags"],
            TEST_DATA_NEGATIVE["info"],
        )
    ],
)
def test_put_mem_negative(new_meme, put_meme, text, url, tags, info):
    response = put_meme.put_mem_api(
        mem_id=new_meme, text=text, url=url, tags=tags, info=info
    )
    Checker().check_status(response, 400)


@allure.feature("Update Meme")
@allure.story("Update not existing meme")
def test_put_not_existing_mem(put_meme):
    response = put_meme.put_mem_api(
        mem_id=9999, text="test", url="https://example.com", tags=["test"], info={"test": "test"}
    )
    Checker().check_status(response, 404)


@allure.feature("Update Meme")
@allure.story("Try to update with invalid token")
def test_put_by_invalid_token(put_meme_invalid_token):
    response = put_meme_invalid_token.put_mem_api(
        mem_id=9999, text="test", url="https://example.com", tags=["test"], info={"test": "test"}
    )
    Checker().check_status(response, 401)
