from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from .transaction import SqlAlchemyUnitOfWork


class SqlAlchemyUowFactory:
    def __init__(self, session_maker: async_sessionmaker[AsyncSession]) -> None:
        self._session_maker = session_maker


    def create(self) -> SqlAlchemyUnitOfWork:
        return SqlAlchemyUnitOfWork(self._session_maker())
