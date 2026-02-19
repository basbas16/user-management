from sqlmodel import Session, select

from src.app.shared.clients.db_management import engine
from src.app.shared.models.userModel import User


class UserManagementService:
    def get_all_user(self):
        results = []
        with Session(engine) as session:
            statement = select(User)
            results = session.exec(statement).all()
        return results

    def get_user_by_key(self, id):

        with Session(engine) as session:
            results = session.get(User, id)
        return results

    def insert_user(self, user: User):

        with Session(engine) as session:
            session.add(user)
            session.commit()


userManagementService = UserManagementService()
