
from config import PER_PAGE
from flask_migrate import Migrate
from sqlalchemy.exc import SQLAlchemyError
from flask import Flask, render_template, send_from_directory, request, session
from models import db, Place,Image
from flask import Flask, render_template, redirect, url_for, flash
from models import db, Place, Location
from form import PlaceForm
from tools import ImageSaver


app = Flask(__name__)  # Создание экземпляра Flask-приложения
application = app  # Создание экземпляра приложения для WSGI-серверов

app.config.from_pyfile('config.py')

db.init_app(app)
migrate = Migrate(app, db)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/locations')
def locations():
    locations = Location.query.all()
    return render_template('locations.html', locations = locations)

@app.route('/posts')
def posts():
    return render_template('posts.html')

@app.route('/post1')
def post1():
    return render_template('post_1.html')

@app.route('/post2')
def post2():
    return render_template('post_2.html')

@app.route('/post3')
def post3():
    return render_template('post_3.html')

@app.route('/post4')
def post4():
    return render_template('post_4.html')

@app.route('/post5')
def post5():
    return render_template('post_5.html')

@app.route('/map')
def map():
    return render_template('map.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/place/<int:place_id>')
def show_place(place_id):
    # Извлекаем локацию из базы данных по ID
    place = Place.query.get_or_404(place_id)
    
    # Получаем все изображения, соответствующие данному place_id
    images = Image.query.filter_by(place_id=place.id).all()  # Извлечение изображений по внешнему ключу

    return render_template('location.html', place=place, images=images)



@app.route('/add_place', methods=['GET', 'POST'])
def add_place():
    if request.method == 'POST':
        # Получение данных из формы
        name = request.form['name']
        location_id = request.form['locations']
        description = request.form['description']
        work_hours = request.form['work_hours']
        address = request.form['address']
        website = request.form.get('website', '')
        price = request.form['price']

        # Создаем новое место
        place = Place(
            name=name,
            location_id=location_id,
            description=description,
            work_hours=work_hours,
            address=address,
            website=website,
            price=price
        )
        
        db.session.add(place)
        db.session.commit()

        # Обработка загруженных изображений
        if 'photos' in request.files:
            files = request.files.getlist('photos')  # Получаем список файлов
            print(f"Files received: {[file.filename for file in files]}")  # Логируем полученные файлы
            
            for photo in files:
                if photo and photo.filename:  # Проверяем, что файл не пустой
                    image_saver = ImageSaver(photo)
                    img_data = image_saver.create_file_data()  # Создаем объект Image
                    
                    if img_data:  # Проверяем, что объект был создан
                        img_data.place_id = place.id  # Связываем изображение с местом
                        success = image_saver.download(img_data)  # Сохраняем и добавляем в базу данных
                        print(f"Image saved: {success}")  # Логируем, было ли успешно сохранено изображение

        return redirect(url_for('index'))  # Перенаправляем после сохранения
    locations =Location.query.all()

    return render_template('add_place.html', locations = locations)

@app.route('/location/<int:location_id>')
def show_location(location_id):
    # Извлекаем локацию
    location = Location.query.get_or_404(location_id)

    # Получаем все места по локации
    places = Place.query.filter_by(location_id=location.id).all()
    places_with_images = []
    for place in places:
        images = Image.query.filter_by(place_id=place.id).all()
        place_data = {
            'id': place.id,
            'name': place.name,
            'images': [{'url': img.url} for img in images]
        }
        places_with_images.append(place_data)
    return render_template('place.html', location=location, places=places_with_images)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)




@app.route('/images/<image_id>')
def image(image_id):
    # Очистка сохраненных данных ввода в сессии
    session['save_input_data'] = {}
    
    # Получение изображения по ID или возврат ошибки 404, если изображение не найдено
    img = db.get_or_404(Image, image_id)
    
    # Отправка файла изображения из папки UPLOAD_FOLDER
    return send_from_directory(app.config['UPLOAD_FOLDER'],
                               img.storage_filename)

@app.route('/tests')
def tests():
    # Список всех тестов для страницы выбора
    all_tests = [
        {
            "id": "theaters", 
            "title": "Театры Москвы", 
            "description": "Проверьте свои знания о легендарных подмостках столицы.", 
            "questions_count": 5
        },
        # Сюда можно добавлять новые тесты (museums, history и т.д.)
    ]
    return render_template('test.html', tests=all_tests)

@app.route('/test/<test_id>', methods=['GET', 'POST'])
def show_test(test_id):
    # База данных вопросов (в идеале их хранить в моделях БД, но для курсовой можно и так)
    questions_db = {
        'theaters': [
            {"id": 1, "question": "Какой театр Москвы является старейшим?", "options": ["Большой театр", "Малый театр", "МХТ им. Чехова"], "correct": 1},
            {"id": 2, "question": "В каком театре занавес украшен знаменитой «Чайкой»?", "options": ["Ленком", "МХТ им. Чехова", "Театр им. Вахтангова"], "correct": 1},
            {"id": 3, "question": "Как называется главная сцена Большого театра?", "options": ["Золотая", "Историческая", "Императорская"], "correct": 1},
            {"id": 4, "question": "Какой театр находится в здании на Тверском бульваре?", "options": ["МХАТ им. Горького", "Театр им. Пушкина", "Оба варианта"], "correct": 2},
            {"id": 5, "question": "Чье имя носит Театр Сатиры?", "options": ["Аркадия Райкина", "Валентина Плучека", "Никого из перечисленных"], "correct": 2}
        ]
    }

    test_data = questions_db.get(test_id)
    if not test_data:
        return "Тест не найден", 404

    title = "Театры Москвы" if test_id == 'theaters' else "Культурный тест"

    if request.method == 'POST':
        score = 0
        explanations = []
        
        for q in test_data:
            user_ans = request.form.get(f"q_{q['id']}")
            is_correct = False
            
            if user_ans is not None:
                user_ans_idx = int(user_ans)
                if user_ans_idx == q['correct']:
                    score += 1
                    is_correct = True
                
                explanations.append({
                    "question": q["question"],
                    "your_answer": q["options"][user_ans_idx],
                    "correct_answer": q["options"][q["correct"]],
                    "correct": is_correct
                })
            else:
                # Если вдруг вопрос пропущен
                explanations.append({
                    "question": q["question"],
                    "your_answer": "Нет ответа",
                    "correct_answer": q["options"][q["correct"]],
                    "correct": False
                })

        percent = int((score / len(test_data)) * 100)
        
        return render_template('test_result.html', 
                               score=score, 
                               total=len(test_data), 
                               percent=percent, 
                               title=title, 
                               explanations=explanations)

    return render_template('show_test.html', questions=test_data, title=title)

