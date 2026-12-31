
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# 1. Users Table
class User(db.Model):

    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )


# 2. Profiles Table
class Profile(db.Model):

    __tablename__ = 'profiles'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        unique=True,
        nullable=False
    )

    preferences = db.Column(db.Text)

    activity_level = db.Column(db.String(50))


# 3. Routines Table
class Routine(db.Model):

    __tablename__ = 'routines'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    routine_data = db.Column(db.Text, nullable=False)


# 4. Progress Table
class Progress(db.Model):

    __tablename__ = 'progress'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    activity = db.Column(db.String(200))

    date = db.Column(db.Date)


# 5. Meals Table
class Meal(db.Model):

    __tablename__ = 'meals'

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    food_name = db.Column(db.String(150))

    nutrition_data = db.Column(db.Text)
