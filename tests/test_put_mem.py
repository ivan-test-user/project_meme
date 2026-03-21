from utils.check_put_mem import CheckPutMem as Check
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
    Check().check_put_meme(
        response, mem_id=new_meme, text=text, url=url, tags=tags, info=info
    )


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
    Check().check_put_meme_negative(response)
