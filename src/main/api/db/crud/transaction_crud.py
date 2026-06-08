from sqlalchemy.orm import Session
from src.main.api.db.models.credit_table import Credit
from src.main.api.db.models.transaction_table import Transaction


class TransactionCrudDb:

    @staticmethod
    def get_transaction_by_id(db: Session, id: int) -> Transaction | None:
        return db.query(Transaction).filter_by(id=id).first()

    @staticmethod
    def get_transaction_by_account_id(db: Session, accountId: int) -> Transaction | None:
        return db.query(Transaction).filter_by(to_account_id=accountId).first()

    @staticmethod
    def delete_transaction(db: Session, id: int) -> None:
        transaction = db.query(Credit).filter_by(id=id).first()
        if transaction:
            db.delete(Transaction)
            db.commit()