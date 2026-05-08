# FastAPI Blog

Навчальний backend-проєкт на FastAPI, Python 3.13, SQLAlchemy 2, Alembic, PostgreSQL, Redis, MongoDB і JWT.

Проєкт зроблений так, щоб його було зручно вивчати новачку: є окрема конфігурація, міграції бази даних, Docker Compose для сервісів, тести, Swagger-документація і приклади запитів.

## Що тут можна вивчити

- Як створювати REST API на FastAPI.
- Як працює валідація даних через Pydantic v2.
- Як підключати PostgreSQL через SQLAlchemy 2.
- Як створювати та застосовувати міграції через Alembic.
- Як використовувати Redis для кешування.
- Як підключати MongoDB як додаткове сховище.
- Як працює JWT-авторизація.
- Як тестувати API через pytest.
- Як перевіряти API через Swagger UI та PowerShell.
- Як користуватися простим frontend-інтерфейсом у браузері.

## Що потрібно перед запуском

Перед початком переконайся, що встановлено:

- Python 3.13.
- Docker Desktop.
- PowerShell.

Усі команди нижче потрібно запускати з кореневої папки проєкту:

```powershell
D:\VSCode_Python_Projects_26\FastAPIBlog
```

## Як запустити проєкт з нуля

### 1. Створити файл налаштувань

```powershell
Copy-Item .env.example .env
```

Ця команда створює локальний файл `.env` на основі прикладу `.env.example`.

Файл `.env` потрібен для налаштувань: підключення до бази даних, Redis, MongoDB, JWT-секрету та інших параметрів.

### 2. Встановити Python-залежності

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Ця команда встановлює всі бібліотеки, які потрібні проєкту.

### 3. Запустити Docker-сервіси

```powershell
docker compose up -d
```

Ця команда запускає:

- PostgreSQL.
- Redis.
- MongoDB.
- pgAdmin.

Прапорець `-d` означає, що контейнери працюватимуть у фоновому режимі.

### 4. Перевірити, що Docker-сервіси запущені

```powershell
docker compose ps
```

Очікувано ти маєш побачити контейнери:

- `postgres_db`
- `redis_db`
- `mongo_db`
- `pgadmin_container`

Для PostgreSQL і Redis бажано бачити статус `healthy`.

### 5. Застосувати міграції бази даних

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

Ця команда створює таблиці в PostgreSQL. Наприклад, таблицю `articles`.

### 6. Запустити тести

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Очікуваний результат:

```text
10 passed
```

Це означає, що основні частини проєкту працюють правильно.

### 7. Запустити FastAPI-сервер

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Після запуску сервер буде доступний за адресою:

```text
http://127.0.0.1:8000
```

Прапорець `--reload` означає, що сервер автоматично перезапускатиметься після змін у коді.

## Корисні адреси після запуску

- API: http://127.0.0.1:8000
- Frontend: http://127.0.0.1:8000/frontend/
- Swagger UI: http://127.0.0.1:8000/docs
- pgAdmin: http://127.0.0.1:5050

## Як запустити frontend

Frontend у цьому проєкті дуже простий: це звичайні файли `HTML`, `CSS` і `JavaScript`.

Окремо встановлювати Node.js, npm або React не потрібно.

Frontend запускається разом із FastAPI-сервером.

### 1. Запусти backend-сервіси

```powershell
docker compose up -d
```

### 2. Застосуй міграції

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

### 3. Запусти FastAPI-сервер

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

### 4. Відкрий frontend у браузері

```text
http://127.0.0.1:8000/frontend/
```

Якщо сторінка відкрилася, frontend працює.

## Як користуватися frontend

Frontend має кілька основних блоків.

### Блок `Стан API`

У цьому блоці є кнопка:

```text
Перевірити
```

Натисни її, щоб frontend перевірив:

- чи відповідає FastAPI-сервер;
- чи є підключення до PostgreSQL.

Якщо все добре, ти побачиш текст приблизно такого типу:

```text
Backend: ok. База даних: ready.
```

### Блок `Авторизація`

Тут можна перевірити JWT-авторизацію.

У полях уже введені навчальні дані:

- `username`: `Vitaliy`
- `password`: `qwerty`

Натисни кнопку:

```text
Увійти
```

Після цього frontend відправить запит на:

```text
POST /auth/login
```

Якщо логін правильний, ти побачиш, що токен отримано.

Потім натисни:

```text
Перевірити користувача
```

Ця кнопка відправляє запит на:

```text
GET /auth/users/me
```

У відповіді має бути користувач `Vitaliy` і його ролі.

### Блок `Нова стаття`

Тут можна створити нову статтю через форму.

Поля:

- `Назва` - назва статті. Має бути унікальною і мінімум 10 символів.
- `Текст` - основний текст статті.
- `User ID` - ID користувача. Для навчального прикладу можна залишити `1`.

Приклад даних:

```text
Назва: Modern FastAPI Lesson 123
Текст: This is a beginner friendly article.
User ID: 1
```

Після заповнення натисни:

```text
Створити статтю
```

Frontend відправить запит на:

```text
POST /api/articles
```

Якщо все добре, нова стаття з'явиться у списку нижче.

Важливо: якщо назва вже існує, backend поверне помилку `409 Conflict`. У такому випадку просто зміни назву статті.

### Блок `Статті`

Тут показується список статей із бази даних.

Кнопка:

```text
Оновити список
```

відправляє запит на:

```text
GET /api/articles
```

Біля кожної статті є дві кнопки.

Кнопка:

```text
Редагувати текст
```

відкриває маленьке вікно браузера, де можна ввести новий текст статті. Після підтвердження frontend відправляє:

```text
PATCH /api/articles/{article_id}
```

Кнопка:

```text
Видалити
```

питає підтвердження і після цього відправляє:

```text
DELETE /api/articles/{article_id}
```

Якщо видалення успішне, сервер повертає:

```text
204 No Content
```

### Блок `Відповідь сервера`

Цей блок показує останню відповідь backend API.

Наприклад:

- результат створення статті;
- список статей;
- JWT-токен;
- повідомлення про помилку;
- відповідь поточного користувача.

Кнопка:

```text
Очистити результат
```

очищає цей блок.

## Як перевірити весь проєкт через frontend

Виконай ці кроки по черзі.

### 1. Запусти Docker

```powershell
docker compose up -d
```

### 2. Перевір Docker

```powershell
docker compose ps
```

Очікувано PostgreSQL і Redis мають бути `healthy`.

### 3. Застосуй міграції

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

### 4. Запусти FastAPI

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

### 5. Відкрий frontend

```text
http://127.0.0.1:8000/frontend/
```

### 6. Натисни `Перевірити`

Очікувано:

```text
Backend: ok. База даних: ready.
```

### 7. Створи статтю

Заповни форму `Нова стаття`.

Наприклад:

```text
Назва: My First FastAPI Article
Текст: I created this article from the frontend.
User ID: 1
```

Натисни:

```text
Створити статтю
```

Очікувано стаття з'явиться у списку.

### 8. Онови список

Натисни:

```text
Оновити список
```

Очікувано ти побачиш створену статтю.

### 9. Відредагуй статтю

Натисни біля статті:

```text
Редагувати текст
```

Введи новий текст і підтвердь.

Очікувано текст статті зміниться.

### 10. Перевір JWT

У блоці `Авторизація` натисни:

```text
Увійти
```

Потім натисни:

```text
Перевірити користувача
```

Очікувано у блоці `Відповідь сервера` буде користувач `Vitaliy`.

### 11. Видали статтю

Натисни біля статті:

```text
Видалити
```

Підтвердь дію.

Очікувано стаття зникне зі списку.

## Як користуватися Swagger UI

Swagger UI - це зручна сторінка в браузері, де можна тестувати API без написання команд вручну.

Відкрий:

```text
http://127.0.0.1:8000/docs
```

Ти побачиш список endpoint-ів. Кожен endpoint має свій метод:

- `GET` - отримати дані.
- `POST` - створити нові дані.
- `PATCH` - частково оновити дані.
- `DELETE` - видалити дані.

Щоб виконати запит у Swagger:

1. Натисни на потрібний endpoint.
2. Натисни кнопку `Try it out`.
3. Якщо endpoint потребує дані, введи JSON у поле `Request body`.
4. Натисни кнопку `Execute`.
5. Нижче з'явиться відповідь сервера.

Важливі кнопки:

- `Try it out` - дозволяє редагувати параметри запиту.
- `Execute` - відправляє запит на сервер.
- `Clear` - очищає введені дані або результат.
- `Authorize` - використовується для JWT-токена, якщо endpoint потребує авторизацію.

## Основні endpoint-и

| Метод | URL | Для чого потрібен |
| --- | --- | --- |
| GET | `/health` | Перевірити, що FastAPI-сервер відповідає |
| GET | `/ready` | Перевірити, що є підключення до PostgreSQL |
| POST | `/auth/login` | Отримати JWT-токен |
| GET | `/auth/users/me` | Перевірити поточного користувача за JWT |
| GET | `/api/articles` | Отримати список статей |
| GET | `/api/articles/{article_id}` | Отримати одну статтю за ID |
| POST | `/api/articles` | Створити нову статтю |
| PATCH | `/api/articles/{article_id}` | Частково оновити статтю |
| DELETE | `/api/articles/{article_id}` | Видалити статтю |

## Перевірка API через PowerShell

Ці команди можна запускати в окремому PowerShell-вікні, коли сервер уже працює.

### 1. Перевірити, що сервер працює

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

Очікувана відповідь:

```json
{
  "status": "ok"
}
```

### 2. Перевірити готовність бази даних

```powershell
Invoke-RestMethod http://127.0.0.1:8000/ready
```

Очікувана відповідь:

```json
{
  "status": "ready"
}
```

### 3. Створити статтю

```powershell
$body = @{
  name = "Modern FastAPI Lesson"
  body = "This is a beginner friendly article."
  user_id = 1
} | ConvertTo-Json

Invoke-RestMethod http://127.0.0.1:8000/api/articles -Method Post -ContentType "application/json" -Body $body
```

Очікувано сервер поверне створену статтю:

```json
{
  "name": "Modern FastAPI Lesson",
  "body": "This is a beginner friendly article.",
  "user_id": 1,
  "id": 2,
  "created_at": "2026-05-07T...",
  "updated_at": "2026-05-07T..."
}
```

Поле `id` може бути іншим, бо база даних сама визначає наступний доступний ID.

Важливо: назва статті має бути унікальною. Якщо створити статтю з такою самою назвою вдруге, сервер поверне помилку `409 Conflict`.

### 4. Отримати список статей

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/articles
```

Очікувано ти отримаєш список статей.

### 5. Отримати одну статтю за ID

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/articles/1
```

Очікувано сервер поверне статтю з `id = 1`.

Якщо статті з таким ID немає, буде відповідь `404 Not Found`.

### 6. Оновити статтю

```powershell
$patch = @{
  body = "Updated text"
} | ConvertTo-Json

Invoke-RestMethod http://127.0.0.1:8000/api/articles/1 -Method Patch -ContentType "application/json" -Body $patch
```

Очікувано сервер поверне оновлену статтю.

`PATCH` дозволяє передавати тільки ті поля, які потрібно змінити.

### 7. Видалити статтю

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/articles/1 -Method Delete
```

Очікувано відповідь буде порожня зі статусом:

```text
204 No Content
```

Це означає, що статтю успішно видалено.

## Перевірка JWT

У проєкті є навчальний користувач:

- username: `Vitaliy`
- password: `qwerty`

### 1. Отримати JWT-токен

```powershell
Invoke-RestMethod http://127.0.0.1:8000/auth/login -Method Post -ContentType "application/x-www-form-urlencoded" -Body "username=Vitaliy&password=qwerty"
```

Очікувана відповідь:

```json
{
  "access_token": "...",
  "token_type": "bearer"
}
```

### 2. Перевірити поточного користувача

Спочатку збережи токен у змінну:

```powershell
$login = Invoke-RestMethod http://127.0.0.1:8000/auth/login -Method Post -ContentType "application/x-www-form-urlencoded" -Body "username=Vitaliy&password=qwerty"
```

Потім відправ запит із заголовком `Authorization`:

```powershell
$headers = @{
  Authorization = "Bearer $($login.access_token)"
}

Invoke-RestMethod http://127.0.0.1:8000/auth/users/me -Headers $headers
```

Очікувано сервер поверне дані користувача:

```json
{
  "sub": "Vitaliy",
  "roles": ["superuser", "admin"],
  "exp": 1778150000
}
```

Поле `exp` - це час, коли токен перестане діяти.

## Як зупинити сервер

Якщо сервер запущений у PowerShell, просто натисни:

```text
Ctrl + C
```

Якщо сервер був запущений у фоновому процесі, можна зупинити його так:

```powershell
Get-CimInstance Win32_Process -Filter "name='python.exe'" |
  Where-Object { $_.CommandLine -like '*uvicorn app.main:app*' } |
  ForEach-Object { Stop-Process -Id $_.ProcessId }
```

## Як зупинити Docker

```powershell
docker compose down
```

Ця команда зупиняє контейнери.

Якщо потрібно також видалити Docker volumes з даними бази, можна виконати:

```powershell
docker compose down -v
```

Будь уважна: команда з `-v` видалить дані PostgreSQL, Redis і MongoDB.

## Типовий навчальний сценарій

1. Запусти Docker:

```powershell
docker compose up -d
```

2. Застосуй міграції:

```powershell
.\.venv\Scripts\python.exe -m alembic upgrade head
```

3. Запусти сервер:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

4. Відкрий Swagger:

```text
http://127.0.0.1:8000/docs
```

5. Створи статтю через `POST /api/articles`.

6. Перевір список через `GET /api/articles`.

7. Онови статтю через `PATCH /api/articles/{article_id}`.

8. Видали статтю через `DELETE /api/articles/{article_id}`.

9. Отримай JWT через `POST /auth/login`.

10. Перевір користувача через `GET /auth/users/me`.

## Коротко про структуру проєкту

```text
app/
  core/
    config.py          # налаштування проєкту
  models/
    article.py         # SQLAlchemy-модель статті
  routers/
    article.py         # endpoints для статей
    users.py           # endpoints для авторизації
  schemas/
    article.py         # Pydantic-схеми
    jwt.py             # схема для JWT
  services/
    db.py              # підключення до PostgreSQL і MongoDB
    redis.py           # робота з Redis-кешем
    jwt.py             # створення та перевірка JWT
    auth.py            # логіка авторизації
    ai.py              # приклад зовнішнього AI-сервісу
  main.py              # головний файл FastAPI-застосунку
  frontend/
    index.html         # сторінка frontend
    styles.css         # стилі frontend
    app.js             # JavaScript-логіка frontend

migrations/            # Alembic-міграції
tests/                 # автоматичні тести
docker-compose.yaml    # Docker-сервіси
requirements.txt       # Python-залежності
.env.example           # приклад налаштувань
```

## Найважливіша ідея

Цей проєкт можна використовувати як навчальний шаблон для сучасного FastAPI backend:

- запускати API;
- створювати endpoints;
- працювати з базою даних;
- писати міграції;
- додавати тести;
- перевіряти все через Swagger або PowerShell.


fork/improved version
