import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = CreateUserRequest(username='Faxc1', password='Pas!sw0rd', role='ROLE_USER')
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_credit_user_request(api_manager):
    user_request = CreateUserRequest(username='Faxc123', password='Pas!sw0rd', role='ROLE_CREDIT_SECRET')
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_account_response(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)
    return response

@pytest.fixture
def create_account_credit_response(api_manager, create_credit_user_request):
    response = api_manager.user_steps.create_account(create_credit_user_request)
    return response