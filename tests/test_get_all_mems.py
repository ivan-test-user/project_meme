from utils.check_get_all_mems import CheckGetAllMems as Check
import allure


@allure.feature("Get All Memes")
@allure.story("Retrieve a list of all memes")
def test_get_all_mems(get_all_mems):
    response = get_all_mems.get_all_mems_api()
    Check().check_get_all_memes(response)
