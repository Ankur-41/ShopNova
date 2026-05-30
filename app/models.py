from app import app,db,login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class User(db.Model,UserMixin):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(25),unique=True,nullable=False)
    email = db.Column(db.String(120),unique=True,nullable=False)
    password = db.Column(db.String(60),nullable=False)
    cart_items = db.relationship('UserCart',backref='user',lazy=True,cascade='all,delete-orphan')

    def __repr__(self):
        return f'{self.username} - {self.email}'

class UserCart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer(),nullable=False)
    product_name = db.Column(db.String(100),nullable=False)
    product_desc = db.Column(db.String(255),nullable=False)
    product_price = db.Column(db.Integer(),nullable=False)
    product_quantity = db.Column(db.Integer(),default=1)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f'{self.product_name} - {self.product_desc} - {self.product_price}'


