import os
from flask import url_for
from datetime import datetime
from sqlalchemy import MetaData
from typing import Optional, List
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.security import check_password_hash
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
import json

class Base(DeclarativeBase):
    metadata=MetaData(naming_convention={
        "ix": 'ix_%(column_0_label)s',
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s"
    })

db=SQLAlchemy(model_class=Base)

class Place(db.Model):
    __tablename__ = 'places'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    description = db.Column(db.String(300), nullable=False)
    # Удалите поле photos, так как оно будет реализовано через связь с Image
    work_hours = db.Column(db.Text, nullable=True)
    address = db.Column(db.String(200), nullable=False)
    website = db.Column(db.String(200), nullable=True)
    price = db.Column(db.Text, nullable=True)

    # Связь с моделью Image
    images = db.relationship('Image', backref='place', lazy=True)  # Устанавливаем связь один-ко-многим

    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)  # Внешний ключ на таблицу places

class Location(db.Model):
    __tablename__ = 'locations'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    places = db.relationship('Place', backref='location', lazy=True)  # Устанавливаем связь один-ко-многим


class Image(db.Model):
    __tablename__ = 'images'
    id = db.Column(db.String(100), primary_key=True)
    file_name = db.Column(db.String(100), nullable=False)
    mime_type = db.Column(db.String(100), nullable=False)
    md5_hash = db.Column(db.String(256), nullable=False, unique=True)
    
    place_id = db.Column(db.Integer, db.ForeignKey('places.id'), nullable=False)  # Внешний ключ на таблицу places

    @property
    def storage_filename(self):
        _, ext = os.path.splitext(self.file_name)
        return self.id + ext

    @property
    def url(self):
        return url_for('image', image_id=self.id)

