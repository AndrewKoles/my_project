import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def account_deposit_request(api_manager: ApiManager, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse):
    account_id = create_account_response.id

    account_deposit_request = AccountDepositRequest(accountId=account_id, amount=1000.5)
    response = api_manager.user_steps.account_deposit(create_user_request, account_deposit_request)
    return response


@pytest.fixture
def account_transfer_request(api_manager: ApiManager, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse) -> AccountTransferRequest:
    from_account_id = create_account_response.id

    create_account_second_response = api_manager.user_steps.create_account(create_user_request)
    to_account_id = create_account_second_response.id

    account_deposit_request = AccountDepositRequest(accountId=from_account_id, amount=1000.5)
    api_manager.user_steps.account_deposit(create_user_request, account_deposit_request)

    return AccountTransferRequest(fromAccountId=from_account_id, toAccountId=to_account_id, amount=1000.5,
)
