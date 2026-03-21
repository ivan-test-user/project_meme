from utils.check_delete import CheckDelete as Check
import allure


@allure.feature("Delete Meme")
@allure.story("Delete an existing meme by ID")
def test_delete_mem(create_meme, delete_meme):
    response, mem_id = create_meme.create_mem_api()
    delete_response = delete_meme.delete_mem_api(mem_id=mem_id)
    Check().check_delete_meme(delete_response, mem_id=mem_id)
