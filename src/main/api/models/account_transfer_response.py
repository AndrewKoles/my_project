from src.main.api.models.base_model import BaseModel


class AccountTranferResponse(BaseModel):
    fromAccountId: int
    toAccountId: int
    fromAccountIdBalance: float