from typing import Any, Self

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine as sqlalchemy_create_engine


class SqlAlchemyDatabase:


    def __init__(
        self,
        db_host: str,
        db_port: int,
        db_name: str,
        db_password: str,
        db_username: str,
        db_driver: str = "asyncpg",
        db_type: str = "postgresql",
    ) -> None:
        self._db_host = db_host
        self._db_port = db_port
        self._db_name = db_name
        self._db_password = db_password
        self._db_username = db_username
        self._db_driver = db_driver
        self._db_type = db_type

        self._engine, self._async_session_maker = self._create_async_instancies()


    @classmethod
    def from_settings(
        cls,
        settings: Any,
    ) -> Self:
        """
        Method for create database from settings;
        Require settings attrs: db_username, db_password, db_host, db_port, db_name
        Settings may have db_driver (default 'asyncpg'), db_type (default 'postgresql')
        :param settings:
        :return: tuple
        """

        try:
            db_driver = settings.db_driver
        except AttributeError:
            db_driver = 'asyncpg'

        try:
            db_type = settings.db_type
        except AttributeError:
            db_type = 'postgresql'
        try:
            db_host = settings.db_host
            db_port = settings.db_port
            db_name = settings.db_name
            db_password = settings.db_password
            db_username = settings.db_username
        except AttributeError:
            raise AttributeError("Settings doesn't have require fields")

        return cls(
            db_host=db_host,
            db_port=db_port,
            db_name=db_name,
            db_password=db_password,
            db_username=db_username,
            db_driver=db_driver,
            db_type=db_type,
        )


    def _create_async_instancies(
        self,
    ) -> tuple[AsyncEngine, async_sessionmaker[AsyncSession]]:
        """

        :return: sqlalchemy async engine
        """
        engine = sqlalchemy_create_engine(
            url=f"{self._db_type}+{self._db_driver}://"
                f"{self._db_username}:{self._db_password}"
                f"@{self._db_host}:{self._db_port}/{self._db_name}",
        )
        async_session_maker = async_sessionmaker(engine)
        return engine, async_session_maker

    @property
    def engine(self) -> AsyncEngine:
        return self._engine

    @property
    def async_session_maker(self) -> async_sessionmaker[AsyncSession]:
        return self._async_session_maker