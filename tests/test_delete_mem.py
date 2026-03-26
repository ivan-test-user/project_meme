from urllib3 import response
from utils.checker import Checker
import allure


@allure.feature("Delete Meme")
@allure.story("Delete an existing meme by ID")
def test_delete_mem(create_meme, delete_meme, get_mem_by_id):
    response, mem_id = create_meme.create_mem_api()
    delete_response = delete_meme.delete_mem_api(mem_id=mem_id)
    Checker().check_status(delete_response, 200)
    Checker().check_text(delete_response, f"Meme with id {mem_id} successfully deleted")

    get_response = get_mem_by_id.get_mem_by_id_api(mem_id=mem_id)
    Checker().check_status(get_response, 404)


@allure.feature("Delete Meme")
@allure.story("Delete not existing meme")
def test_delete_not_existing_mem(delete_meme):
    response = delete_meme.delete_mem_api(mem_id=9999)
    Checker().check_status(response, 404)


@allure.feature("Delete Meme")
@allure.story("Try to delete with invalid token")
def test_delete_meme_by_invalid_token(delete_meme_invalid_token):
    response = delete_meme_invalid_token.delete_mem_api(mem_id=99)
    Checker().check_status(response, 401)
