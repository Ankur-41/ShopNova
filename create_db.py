from app import app,db
from app.models import User,UserCart

with app.app_context():
    db.create_all()
    print('created')

