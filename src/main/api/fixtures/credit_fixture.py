import pytest

from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_request import CreditRequest


@pytest.fixture
def create_credit_request(api_manager, create_account_credit_response, create_credit_user_request):
    account_id = create_account_credit_response.id
    credit_request = CreditRequest(accountId=account_id, amount=6000, termMonths=12)
    response = api_manager.credit_steps.create_credit(create_credit_user_request, credit_request)
    credit_id = response.creditId
    amount = response.amount
    return CreditRepayRequest(creditId=credit_id, amount=amount, accountId=account_id)
