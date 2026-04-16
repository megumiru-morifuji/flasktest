#blogapp/blog.py

from flask import Blueprint,render_template,request,redirect,url_for,flash
from ..models import Post
from .. import db
from ..auth.routes import login_required

#'blog'という名前のBlueprintを作成
blog_bp=Blueprint('blog',__name__)

@blog_bp.route('/')
def home():
    return "<h1>これがFlaskアプリです</h1>"

@blog_bp.route('/posts')
@login_required
def posts():
        all_post=Post.query.order_by(Post.id.desc()).all()
        return render_template('posts.html',posts=all_post)

@blog_bp.route('/posts/new',methods=['GET','POST'])
@login_required
def new_post():
     if request.method=='POST':
          title=request.form['title']
          content=request.form['content']
          new_post=Post(title=title,content=content)
          db.session.add(new_post)
          db.session.commit()
          flash('新しい記事が投稿されました')
          return redirect(url_for('blog.posts'))
     return render_template('new_post.html')

@blog_bp.route('/posts/<int:post_id>')
@login_required
def post_detail(post_id):
     post=Post.query.get_or_404(post_id)
     return render_template('post_detail.html',post=post)

@blog_bp.route('/posts/<int:post_id>/edit',methods=['GET','POST'])
@login_required
def edit_post(post_id):
     post=Post.query.get_or_404(post_id)
     if request.method=='POST':
          post.title=request.form['title']
          post.content=request.form['content']
          db.session.commit()
          flash('記事が更新されました')
          return redirect(url_for('blog.post_detail',post_id=post.id))
     return render_template('edit_post.html',post=post)

@blog_bp.route('/posts/<int:post_id>/delete',methods=['POST'])
@login_required
def delete_post(post_id):
     post=Post.query.get_or_404(post_id)
     db.session.delete(post)
     db.session.commit()
     flash('記事が削除されました','success')
     return redirect(url_for('blog.posts'))

