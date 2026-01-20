from flask import Flask, redirect, url_for
import os
from sqlalchemy import text
from .model.user import db
from .model.activity import UserActivity
from .model.teacher import Teacher, StudentNote
from .extensions import oauth
from .routes.auth import auth_bp
from .routes.manage import manage_bp

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key_here'
    # Ensure Flask instance folder exists and use absolute path for SQLite
    os.makedirs(app.instance_path, exist_ok=True)
    sqlite_path = os.path.join(app.instance_path, 'app.db')
    # Normalize for sqlite URI
    sqlite_uri = 'sqlite:///' + sqlite_path.replace('\\', '/')
    app.config['SQLALCHEMY_DATABASE_URI'] = sqlite_uri
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    # Initialize OAuth
    oauth.init_app(app)
    oauth.register(
        name='google',
        client_id=os.getenv('GOOGLE_CLIENT_ID'),
        client_secret=os.getenv('GOOGLE_CLIENT_SECRET'),
        server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
        client_kwargs={'scope': 'openid email profile'}
    )
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(manage_bp)

    @app.route('/')
    def index():
        return redirect(url_for('auth.login'))
    
    with app.app_context():
        db.create_all()
        # Ensure new columns exist in older DBs (simple fallback for development)
        try:
            with db.engine.connect() as conn:
                res = conn.execute(text("PRAGMA table_info('users')")).fetchall()
                cols = [r[1] for r in res]
                if 'is_admin' not in cols:
                    conn.execute(text("ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT 0"))
                    conn.commit()
                if 'profile_image' not in cols:
                    conn.execute(text("ALTER TABLE users ADD COLUMN profile_image VARCHAR(255)"))
                    conn.commit()
                if 'first_name' not in cols:
                    conn.execute(text("ALTER TABLE users ADD COLUMN first_name VARCHAR(80)"))
                    conn.commit()
                if 'last_name' not in cols:
                    conn.execute(text("ALTER TABLE users ADD COLUMN last_name VARCHAR(80)"))
                    conn.commit()
                if 'phone' not in cols:
                    conn.execute(text("ALTER TABLE users ADD COLUMN phone VARCHAR(20)"))
                    conn.commit()
        except Exception as e:
            print(f"Migration error: {e}")
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
