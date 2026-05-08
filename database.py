

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2581a07213d441ca87ba5a9ee87a6834-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgyMzQxOTQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwNzA0LTY0MDEtN2MwYS1hNzBmLTI1NmYyOTkxM2M5ZiJdfSwicnciOnsibnMiOlsiMDE5ZTA3MDQtNjQwMS03YzBhLWE3MGYtMjU2ZjI5OTEzYzlmIl19fSwicmlkIjoiYTI1MmJiMjMtYjg1OC00MDBkLWExZjAtNGM4NmFjNzAzNmVkIn0.DVC76YEWiqLAWFUScsHeTCpxDSOXzygUdaP8E6yVjZ9Duma3xillxFTkgctclX--_bNviSPYu8q9BXrfJ5C2Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

