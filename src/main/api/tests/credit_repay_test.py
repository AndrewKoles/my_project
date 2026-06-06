import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.fixtures.credit_fixture import create_credit_request
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.models.credit_response import CreditResponse


@pytest.mark.api
class TestCreditRepayRequest:
    def test_credit_repay_request(self, api_manager: ApiManager,db_session: Session, create_credit_user_request: CreateUserRequest, create_account_credit_response: CreateAccountResponse, create_credit_request: CreditResponse):
        account_id = create_account_credit_response.id
        credit_id = create_credit_request.creditId
        amount = create_credit_request.amount

        credit_repay_request = CreditRepayRequest(creditId=credit_id, accountId=account_id, amount=amount)
        response = api_manager.credit_steps.credit_repay(create_credit_user_request, credit_repay_request)

        assert response.amountDeposited == credit_repay_request.amount
        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, credit_repay_request.accountId)
        assert transaction_from_db.to_account_id == credit_repay_request.accountId, 'Созданная транзацкция отправлена на другой счёт'
        assert transaction_from_db.amount is not None, 'Транзакция пустая'
        assert transaction_from_db.transaction_type == "credit_issuance", 'Некорректный тип транзакции'

    def test_credit_repay_request_negative(self, api_manager: ApiManager,db_session: Session, create_credit_user_request: CreateUserRequest, create_account_credit_response: CreateAccountResponse, create_credit_request: CreditResponse):
        account_id = create_account_credit_response.id
        credit_id = create_credit_request.creditId

        credit_repay_request = CreditRepayRequest(creditId=credit_id, accountId=account_id, amount=0)
        api_manager.credit_steps.credit_repay_negative(create_credit_user_request, credit_repay_request)

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, credit_repay_request.accountId)
        assert transaction_from_db.amount == create_credit_request.amount, 'Счёт стал меньше, ошибка в тесте'
