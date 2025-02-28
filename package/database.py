from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy import select,text
from sqlalchemy.orm import declarative_base
from package import app,db

Base = declarative_base()

class user(db.Model):
    _tablename_='user'
    user_id = db.Column(db.Integer,primary_key=True,autoincrement=True)
    email = db.Column(db.String,unique=True)
    gender = db.Column(db.String,unique=True)
    name = db.Column(db.String,unique=True)
    profile_photo = db.Column(db.String,unique=True)
    age = db.Column(db.Integer,unique=True)
    password = db.Column(db.String,unique=True)

