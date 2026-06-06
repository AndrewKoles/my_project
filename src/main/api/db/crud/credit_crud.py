from sqlalchemy.orm import Session
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.credit_table import Credit


class CreditCrudDb:
    @staticmethod
    def get_credit_by_id(db: Session, id: int) -> Credit | None:
        return db.query(Credit).filter_by(id=id).first()

    @staticmethod
    def delete_credit(db: Session, credit_id: int) -> None:
        account = db.query(Credit).filter_by(id=credit_id).first()
        if account:
            db.delete(Credit)
            db.commit()