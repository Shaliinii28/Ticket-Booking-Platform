from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy import select,text
from sqlalchemy.orm import declarative_base
from flask_bcrypt import Bcrypt
from flask_restful import Api


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///database.sqlite3'
app.config['SECRET_KEY'] = '40952c14410365da0bf1e96da35c23229f730cbd'

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
api = Api(app)


from package import apis
from package import routes





