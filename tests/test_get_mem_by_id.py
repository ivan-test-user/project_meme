from urllib3 import response
from utils.checker import Checker
import random
import allure


@allure.feature("Get Meme by ID")
@allure.story("Retrieve a meme by its unique ID")
def test_get_mem_by_id(new_meme, get_mem_by_id):
    response = get_mem_by_id.get_mem_by_id_api(mem_id=new_meme)
    Checker().check_status(response, 200)
    Checker().check_json_fields(response, {"id": new_meme})


@allure.feature("Get Meme by ID")
@allure.story("Attempt to retrieve a meme with an invalid ID")
def test_negative_get_mem_by_id_first(get_mem_by_id):
    invalid_id = random.randint(9999, 10000)
    response = get_mem_by_id.get_mem_by_id_api(mem_id=invalid_id)
    Checker().check_status(response, 404)


@allure.feature("Get Meme by ID")
@allure.story("Attempt to retrieve a meme with a non-numeric ID")
def test_negative_get_mem_by_str_id(get_mem_by_id):
    invalid_id = "string_id"
    response = get_mem_by_id.get_mem_by_id_api(mem_id=invalid_id)
    Checker().check_status(response, 404)


@allure.feature("Get Meme by ID")
@allure.story("Try to get all mems with invalid token")
def test_get_all_mems_by_invalid_token(get_mem_by_id_invalid_token):
    random_id = random.randint(1, 1000)
    response = get_mem_by_id_invalid_token.get_mem_by_id_api(mem_id=random_id)
    Checker().check_status(response, 401)
