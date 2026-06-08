import requests
from requests import Response
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.account_transfer_response import AccountTranferResponse
from src.main.api.requests.requester import Requester

class AccountTransferRequester(Requester):
    def post(self, account_tranfer_request: AccountTransferRequest) -> AccountTranferResponse | Response:
        url = f"{self.base_url}/account/transfer"
        response = requests.post(
            url=url,
            json=account_tranfer_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return AccountTranferResponse(**response.json())