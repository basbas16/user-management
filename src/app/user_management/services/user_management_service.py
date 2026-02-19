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

    def get_user_by_username_and_email(self, username: str, email: str):
        results = []
        with Session(engine) as session:
            statement = select(User).where(
                User.username == username, User.email == email
            )
            results = session.exec(statement).all()
        return results

    def insert_user(self, user: User):

        with Session(engine) as session:
            session.add(user)
            session.commit()


userManagementService = UserManagementService()
