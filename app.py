from flask import Flask,jsonify,request,g, abort,render_template,redirect,url_for,flash
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from db import Base, engine, SessionLocal
from models import User

def create_app():
        app = Flask(__name__)
        app.secret_key = "dev-secret"
        # --- DDL 適用(簡便手段)---
        try:
                with engine.begin() as conn:
                        Base.metadata.create_all(bind=conn)
        except IntegrityError as e:
                print(e)
        finally:
                pass
        
        
        # --- route ---
        @app.get('/')
        def index():
                db = get_db()
                users = db.scalars(select(User).order_by(User.id.asc())).all()
                return render_template(
                        'index.html',
                        users=users
                        )
                
                
        # ---リクエスト探知のセッションライフサイクル---
        def get_db():
                if "db" not in g:
                        g.db = SessionLocal()
                return g.db

        @app.teardown_appcontext
        def tear_down_db(_exc):
                db = g.pop("db", None)
                if db is not None:
                        db.close()
        
        # --- 一覧表示 ---
        @app.post("/add_user")
        def add_user():
                username = (request.form.get("username") or "").strip()
                if not username:
                        abort(400,"username is required")
                email = (request.form.get("email") or "").strip()
                if not email:
                        abort(400, "email is required")
                
                db = get_db()
                user = User(username=username,email=email)
                db.add(user)
                try:
                        db.commit()
                        flash('ユーザを登録しました',"success")
                except IntegrityError:
                        db.rollback() # ユニーク制約違反の時、弾く
                        if not username:
                                abort(400,"username is required")
                        if not email:
                                abort(400, "email is required")
                # db.refresh(user) # DB側で確定した id / default値を再読込
                return redirect(url_for("index"))
                # --- ヘルスチェック ---
        @app.get("/health")
        def health():
                db = get_db()
                db.execute(select(1))
                return {"status" : "ok"}
        return app

app = create_app()

if __name__ == "main":
        app.run(host='0.0.0.0', port=8000, debug=True)
