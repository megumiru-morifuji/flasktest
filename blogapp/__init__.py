from flask import Flask,render_template,request,redirect,url_for,flash
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# AQLAlchemyのインスタンスを作成し
db=SQLAlchemy()

def create_app():
    app=Flask(__name__)
    # データベースの設定
    app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///mydatabase.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
    app.config['SECRET_KEY']='usagi_rasukaru'
    #SQLAlchemyの初期化
    db.init_app(app)

    migrate = Migrate(app, db)  # 追加


    #Blueprintをインポートして登録
    from .blog.routes import blog_bp
    app.register_blueprint(blog_bp)

    from .auth import auth_bp
    app.register_blueprint(auth_bp)


    return app
