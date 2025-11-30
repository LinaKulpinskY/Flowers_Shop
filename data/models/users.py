import datetime
import sqlalchemy
from sqlalchemy import orm
from ..db_session import SqlAlchemyBase
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import UserMixin



class User(SqlAlchemyBase, UserMixin):
    __tablename__ = 'users'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    name = sqlalchemy.Column(sqlalchemy.String, nullable=True)
    email = sqlalchemy.Column(sqlalchemy.String, nullable=True, index=True, unique=True)
    hashed_password = sqlalchemy.Column(sqlalchemy.String, nullable=True)
    created_date = sqlalchemy.Column(sqlalchemy.DateTime,
                                     default=datetime.datetime.now)
    photo_path = sqlalchemy.Column(sqlalchemy.String, default='static/image/profile_pictures/0.jpg')
    href = sqlalchemy.Column(sqlalchemy.String, nullable=True)

    orders_maked = orm.relationship('Post', secondary='readers_to_posts', backref='users')
    address = sqlalchemy.Column(sqlalchemy.String)


    def set_password(self, password):
        self.hashed_password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.hashed_password, password)

    def __str__(self):
        return f'{self.name}'

    def to_dict(self):
        return {'id': self.id, 'name':self.name, 'href':self.href, }