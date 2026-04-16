from flask import Flask,render_template,request,redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
from . import db

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(80),unique=True,nullable=False)
    password=db.Column(db.String(128))
    email=db.Column(db.String(120),unique=True,nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'

# ブログ記事を保存するための設計図
class Post(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=False)
    content=db.Column(db.Text,nullable=False)

    def __repr__(self):
        return f'<Post {self.title}>'
