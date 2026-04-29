import uuid
import os
import hashlib
from flask import current_app
from werkzeug.utils import secure_filename
from sqlalchemy.exc import SQLAlchemyError
from models import db, Image  # Импортируйте ваши модели

class ImageSaver:
    def __init__(self, file):
        self.file = file
        self.md5_hash = None  # Инициализация для хеша

    def create_file_data(self):
        file_name = secure_filename(self.file.filename)
        self.md5_hash = hashlib.md5(self.file.read()).hexdigest()
        self.file.seek(0)  # Возвращаем указатель файла в начало

        img = Image(
            id=str(uuid.uuid4()),  
            file_name=file_name,  
            mime_type=self.file.mimetype,  
            md5_hash=self.md5_hash  
        )
        return img
    
    def download(self, img):  
        try:
            img_path = os.path.join(current_app.config['UPLOAD_FOLDER'], img.storage_filename)
            self.file.save(img_path)
            db.session.add(img)  # Добавляем изображение в сессию
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            return None
        return True
