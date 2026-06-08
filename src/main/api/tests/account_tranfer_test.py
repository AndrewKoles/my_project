import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestTransferDeposit:
    def test_account_transfer(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, account_transfer_request: AccountTransferRequest):
        response = api_manager.user_steps.account_transfer(create_user_request, account_transfer_request)

        assert response.fromAccountIdBalance == 0

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, account_transfer_request.toAccountId)
        assert transaction_from_db.to_account_id == account_transfer_request.toAccountId, 'Созданная транзацкция отправлена на другой счёт'
        assert transaction_from_db.transaction_type == "transfer", 'Некорректный тип транзакции'
        assert transaction_from_db is not None, 'Транзакция создана'

    def test_account_transfer_negative(self, api_manager: ApiManager, db_session: Session, create_user_request: CreateUserRequest, account_transfer_request: AccountTransferRequest):

        negative_transfer = AccountTransferRequest(fromAccountId=account_transfer_request.fromAccountId, toAccountId=account_transfer_request.toAccountId, amount=-1,)
        api_manager.user_steps.account_transfer_negative(create_user_request, negative_transfer)

        transaction_from_db = Transaction.get_transaction_by_account_id(db_session, negative_transfer.toAccountId)
        assert transaction_from_db is None, 'Транзакция создана, ошибка в тесте'
