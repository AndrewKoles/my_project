from src.main.api.models.credit_request import CreditRequest
from src.main.api.models.credit_response import CreditResponse
from src.main.api.requests.requester import Requester
import requests


class CreditRequester(Requester):
    def post(self, credit_request: CreditRequest) -> CreditResponse | Response:
        url = f"{self.base_url}/credit/request"
        response = requests.post(
            url=url,
            json=credit_request.model_dump(),
            headers=self.headers
        )
        print(response.status_code, response.json())
        self.response_spec(response)
        return CreditResponse(**response.json())