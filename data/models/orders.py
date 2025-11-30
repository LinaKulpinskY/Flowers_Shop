import datetime
import sqlalchemy
from sqlalchemy import orm
from ..db_session import SqlAlchemyBase
from data.config import *
from data import db_session


class Order(SqlAlchemyBase):
    __tablename__ = 'orders'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    order_contents = sqlalchemy.Column(sqlalchemy.String)
    user_id = sqlalchemy.Column(sqlalchemy.Integer, sqlalchemy.ForeignKey('users.id'))


    def to_dict(self):
        return {'id': self.id,'title': self.title, 'content': self.content, 'user_id':self.user_id, 'views': self.views,
                'likes': self.likes}

    # def set_values(self, title, content, tags, user):
    #     from data.users import User
    #     from data.tags import Tag
    #     self.title = title
    #     self.content = content
    #     sess = db_session.create_session()
    #     for i in tags:
    #         a = sess.query(Tag).filter(Tag.id == i).first()
    #         self.tags.append(a)
    #     if len(self.content) <= SHORT_POST_LENGTH:
    #         self.short = self.content
    #     else:
    #         self.short = self.content[:SHORT_POST_LENGTH] + '...'
    #     self.user = sess.query(User).filter(User.id == user).first()
    #     self.href = f'/post/{len(sess.query(Post).all()) + 1}'
    #     sess.commit()
    #     sess.close()
