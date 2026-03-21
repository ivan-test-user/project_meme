from utils.check_get_mem_by_id import CheckMemById as Check
import random
import allure


@allure.feature("Get Meme by ID")
@allure.story("Retrieve a meme by its unique ID")
def test_get_mem_by_id(new_meme, get_mem_by_id):
    response = get_mem_by_id.get_mem_by_id_api(mem_id=new_meme)
    Check().check_get_mem_by_id(response, mem_id=new_meme)


@allure.feature("Get Meme by ID")
@allure.story("Attempt to retrieve a meme with an invalid ID")
def test_negative_get_mem_by_id_first(get_mem_by_id):
    invalid_id = random.randint(9999, 10000)
    response = get_mem_by_id.get_mem_by_id_api(mem_id=invalid_id)
    Check().check_get_mem_by_invalid_id(response)


@allure.feature("Get Meme by ID")
@allure.story("Attempt to retrieve a meme with a non-numeric ID")
def test_negative_get_mem_by_str_id(get_mem_by_id):
    invalid_id = "string_id"
    response = get_mem_by_id.get_mem_by_id_api(mem_id=invalid_id)
    Check().check_get_mem_by_invalid_id(response)
    
