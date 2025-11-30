import datetime
import sqlalchemy
from sqlalchemy import orm
from ..db_session import SqlAlchemyBase
from data.config import *
from data import db_session

class Good(SqlAlchemyBase):
    __tablename__ = 'orders'

    id = sqlalchemy.Column(sqlalchemy.Integer, primary_key=True, autoincrement=True)
    title = sqlalchemy.Column(sqlalchemy.String, nullable=True)
    flower_type = sqlalchemy.Column(sqlalchemy.Integer)
    cost = sqlalchemy.Column(sqlalchemy.Double)
    rating = sqlalchemy.Column(sqlalchemy.Double, nullable = True)
    available_locations = sqlalchemy.Column(sqlalchemy.String, nullable=True)
