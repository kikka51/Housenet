# app.py の追加・変更例

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy # SQLAlchemyをインポート

app = Flask(__name__)

# データベース設定：アプリのルートに 'site.db' というファイルを作成
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)

# データベースに保存したいデータの構造（モデル）を定義
class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(100), nullable=False)
    inspector_name = db.Column(db.String(50), nullable=False)
    # 検査結果など、必要なフィールドを追加

    def __repr__(self):
        return f"Property('{self.address}', '{self.inspector_name}')"

# アプリ起動前に、データベースファイルとテーブルを作成するための処理
# PowerShellで python を実行し、以下のコマンドを実行
# >>> from app import db, app
# >>> with app.app_context():
# ...     db.create_all()
# ...
