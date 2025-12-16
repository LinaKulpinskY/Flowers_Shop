from data import db_session
from data.models.goods import Good
from data.models.users import User

db_session.global_init("db/flowersShop.db")

def add_user(name, email, password):
    user = User()
    sess = db_session.create_session()
    id = len(sess.query(User).all()) + 1
    if sess.query(User).filter(User.name == name).first() or sess.query(User).filter(User.email == email).first():
        return False
    user.name = name
    user.email = email
    user.set_password(password)
    user.href = f'author/{id}'
    sess.add(user)
    sess.commit()
    sess.close()

def add_flower(name, type, cost, rating, locs):
    flower = Good()
    flower.title = name
    flower.flower_type = type
    flower.cost = cost
    flower.rating = rating
    flower.available_locations = locs
    sess = db_session.create_session()
    sess.add(flower)
    sess.commit()
    sess.close()

sess = db_session.create_session()
x = sess.query(Good).all()
for i in x:
    print(i.title)
sess.commit()
sess.close()