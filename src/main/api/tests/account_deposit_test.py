import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestAccountDeposit:
    def test_account_deposit(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse):
        account_id = create_account_response.id

        account_deposit_request = AccountDepositRequest(accountId=account_id, amount=1000.5)
        response = api_manager.user_steps.account_deposit(create_user_request, account_deposit_request)

        assert response.balance == account_deposit_request.amount

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, account_deposit_request.accountId)
        assert transaction_from_db.to_account_id == account_deposit_request.accountId, 'Созданная транзацкция отправлена на другой счёт'
        assert transaction_from_db.amount is not None, 'Транзакция пустая'
        assert transaction_from_db.transaction_type == "deposit", 'Некорректный тип транзакции'

    def test_account_deposit_negative(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse):
        account_id = create_account_response.id

        account_deposit_request = AccountDepositRequest(accountId=account_id, amount=9001)
        api_manager.user_steps.account_deposit_negative(create_user_request, account_deposit_request)

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, account_deposit_request.accountId)
        assert transaction_from_db is None, 'Транзакция создана, ошибка в тесте'
