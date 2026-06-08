import pytest
from requests import Session
from src.main.api.db.crud.credit_crud import CreditCrudDb
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse


@pytest.mark.api
class TestCreditRequest:
    def test_credit_request(self, api_manager: ApiManager,db_session: Session, create_credit_user_request: CreateUserRequest, create_account_credit_response: CreateAccountResponse):

        credit_request = CreditRequest(accountId=create_account_credit_response.id, amount=5000, termMonths=12)
        response = api_manager.credit_steps.create_credit(create_credit_user_request, credit_request)

        assert response.amount == credit_request.amount

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db.id == response.creditId, 'Кредит не создан. Id нет в БД'
        assert credit_from_db.term_months == response.termMonths, 'Срок кредита в БД не соответствует запросу'

    def test_credit_request_negative(self, api_manager: ApiManager,db_session: Session, create_credit_user_request: CreditRequest, create_account_credit_response: CreateAccountResponse):

        credit_request = CreditRequest(accountId=create_account_credit_response.id, amount=0, termMonths=12)
        api_manager.credit_steps.create_credit_negative(create_credit_user_request, credit_request)

        credit_from_db = CreditCrudDb.get_credit_by_id(db_session, credit_request.accountId)
        assert credit_from_db is None, 'Кредит создан, ошибка в тесте'