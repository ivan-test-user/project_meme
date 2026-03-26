import pytest
from endpoints.api_authorize import AuthorizeApi
from endpoints.api_create_mem import CreateMemeApi
from endpoints.api_delete_mem import DeleteMemeApi
from endpoints.api_get_all_mems import GetAllMemesApi
from endpoints.api_put_mem import PutMemeApi
from endpoints.api_get_mem_by_id import GetMemByIdApi


@pytest.fixture(scope="session")
def token():
    token = AuthorizeApi().get_token("ivan_qa")
    return token


@pytest.fixture(scope="function")
def create_meme(token):
    api = CreateMemeApi(token=token)
    return api


@pytest.fixture(scope="function")
def create_meme_invalid_token():
    api = CreateMemeApi(token="invalid_token")
    return api


@pytest.fixture(scope="function")
def new_meme(token, create_meme, delete_meme):
    response, mem_id = create_meme.create_mem_api()

    yield mem_id

    delete_meme.delete_mem_api(mem_id=mem_id)


@pytest.fixture(scope="function")
def delete_meme(token):
    api = DeleteMemeApi(token=token)
    return api


@pytest.fixture(scope="function")
def delete_meme_invalid_token():
    api = DeleteMemeApi(token="invalid_token")
    return api


@pytest.fixture(scope="function")
def put_meme(token):
    api = PutMemeApi(token=token)
    return api


@pytest.fixture(scope="function")
def put_meme_invalid_token():
    api = PutMemeApi(token="invalid_token")
    return api


@pytest.fixture(scope="function")
def get_all_mems(token):
    api = GetAllMemesApi(token=token)
    return api


@pytest.fixture(scope="function")
def get_all_mems_invalid_token():
    api = GetAllMemesApi(token="invalid_token")
    return api


@pytest.fixture(scope="function")
def get_mem_by_id(token):
    api = GetMemByIdApi(token=token)
    return api


@pytest.fixture(scope="function")
def get_mem_by_id_invalid_token():
    api = GetMemByIdApi(token="invalid_token")
    return api
