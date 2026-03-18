

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-61f0eb46255448a789433ae2accadac1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MjIxMjMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwMDA5LTgwMDEtN2M1Yi05MDFhLWIzMjNlNjRkNmNjMCJdfSwicnciOnsibnMiOlsiMDE5ZDAwMDktODAwMS03YzViLTkwMWEtYjMyM2U2NGQ2Y2MwIl19fSwicmlkIjoiYmUzYzkzNDctNDdmMy00YzgxLWIyMDItY2FjYjIwZGQ5NzczIn0.PRkRwlZrhdU8m-EUE3PyIlnS42lOR4c258lYumZv3kw0slfqhqh-M8ppak6Kj6s_IFV4vxI-kAaL2I9I4FYtDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

