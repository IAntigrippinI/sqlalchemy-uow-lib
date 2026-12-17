## Common lib for work with sqlalchemy transaction

### Version: 0.1.1

### Using
    create database:


```python
database = SqlAlchemyDatabase(
    db_host=db_host,
    db_port=db_port,
    db_name=db_name,
    db_password=db_password,
    db_username=db_username,
)
```
or create from settings:
```python
database = SqlAlchemyDatabase.from_settings(
    settings=settings
)
```
 Require settings attrs: db_username, db_password, db_host, db_port, db_name
 Settings may have db_driver (default 'asyncpg'), db_type (default 'postgresql')
 Example settings:
 ```python
@dataclass(frozen=True)
class Settings:
    db_host: str
    db_port: int
    db_name: str
    db_password: str
    db_username: str
```

create repositories:
```python
class MyRepository(SqlAlchemyRepository):
    ...
```


Create UoW from 
```python
class MyUoW(SqlAlchemyUnitOfWork):
    def __init__(self, session: AsyncSession):
        super().init(session)
        self.my_repo = MyRepository(self._session)
```

Create UoWFactory from SqlAlchemyUowFactory:
```python
class MyUoWFactory(SqlAlchemyUowFactory):
    def create(self) -> SqlAlchemyUnitOfWork: 
        self.session = self._async_session_maker()
        return MyUoW(session)
```



Use in app:
```python
    uow = MyUoWFactory(database.async_session_maker)

    async with uow.create() as transaction:
        await transaction.my_repo.some_method()

```
