from utils.checker import Checker
import allure


@allure.feature("Get All Memes")
@allure.story("Retrieve a list of all memes")
def test_get_all_mems(get_all_mems):
    response = get_all_mems.get_all_mems_api()
    print(response.json())
    Checker().check_status(response, 200)
    Checker().check_json_type(response, dict)
    Checker().check_json_dict(response)


@allure.feature("Get Meme by ID")
@allure.story("Try to get all mems with invalid token")
def test_get_all_mems_by_invalid_token(get_all_mems_invalid_token):
    response = get_all_mems_invalid_token.get_all_mems_api()
    Checker().check_status(response, 401)


