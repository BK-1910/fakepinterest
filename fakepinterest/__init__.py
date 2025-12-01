# Instalar flask flask-sqlalchemy flask-login flask-bcrypt
from flask import Flask, render_template, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt


app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///fakepinterest.db"
app.config["SECRET_KEY"] = "8be20c3491c307561543721ea388fd9c26e0da452dcdbadb38237200895724ff"
app.config["UPLOAD_FOLDER"] = "static/fotos_posts"

database = SQLAlchemy(app)

bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view="homepage"

from fakepinterest import routes