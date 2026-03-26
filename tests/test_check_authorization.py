import allure
from utils.checker import Checker
from endpoints.api_authorize import AuthorizeApi


@allure.feature("Check Authorization")
@allure.story("Check authorization with valid token")
def test_check_authorization():
    token = AuthorizeApi().get_token("ivan_qa")
    response = AuthorizeApi().check_authorization(token=token, name="ivan_qa")
    print(response.text)
    Checker().check_status(response, 200)
    Checker().check_text(response, f"Token is alive. Username is ivan_qa")


@allure.feature("Check Authorization")
@allure.story("Check authorization with invalid token")
def test_check_authorization_invalid_token():
    token = "invalid_token"
    response = AuthorizeApi().check_authorization(token=token, name="ivan_qa")
    print(response.text)
    Checker().check_status(response, 404)
    Checker().check_text(response, "Token not found")
