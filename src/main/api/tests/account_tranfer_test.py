import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestTransferDeposit:
    def test_account_transfer(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse):
        account_id = create_account_response.id

        create_account_second_response = api_manager.user_steps.create_account(create_user_request)

        account_second_id = create_account_second_response.id

        account_deposit_request = AccountDepositRequest(accountId=account_id, amount=1000.5)
        api_manager.user_steps.account_deposit(create_user_request, account_deposit_request)

        account_transfer_request = AccountTransferRequest(fromAccountId=account_id, toAccountId=account_second_id, amount=1000.5)
        response = api_manager.user_steps.account_transfer(create_user_request, account_transfer_request)

        assert response.fromAccountIdBalance == 0

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, account_transfer_request.toAccountId)
        assert transaction_from_db.to_account_id == account_transfer_request.toAccountId, 'Созданная транзацкция отправлена на другой счёт'
        assert transaction_from_db.transaction_type == "transfer", 'Некорректный тип транзакции'
        assert transaction_from_db is not None, 'Транзакция создана'

    def test_account_transfer_negative(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, create_account_response: CreateAccountResponse):
        account_id = create_account_response.id

        create_account_second_response = api_manager.user_steps.create_account(create_user_request)
        account_second_id = create_account_second_response.id

        account_deposit_request = AccountDepositRequest(accountId=account_id, amount=1000.5)
        api_manager.user_steps.account_deposit(create_user_request, account_deposit_request)

        account_transfer_request = AccountTransferRequest(fromAccountId=account_id, toAccountId=account_second_id, amount=-1)
        api_manager.user_steps.account_transfer_negative(create_user_request, account_transfer_request)

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, account_transfer_request.toAccountId)
        assert transaction_from_db is None, 'Транзакция создана, ошибка в тесте'

