# Django Project

## Описание

Это проект блога на Django

## Функции

- регистрация и авторизация
- создание, редактирование и удаление постов
- просмотр списка постов
- комментарии поста и поиск
- редактирование профиля
- возможность оставлять комментарии

## Установка и настройка

### Клонирование репозитория
```bash
git clone https://githun.com/project-name-link.git
cd myproject

```

### Создание виртуального окружения
```bash
python -m venv .venv
source venv/bin/activate
venv/Scripts/activate

```

### Установка зависимостей
```bash
pip install -r requirements.txt

```

### Приминение миграций
```bash
python manage.py migrates

```
### Создание суперпользователя
```bash
python manage.py createsuperuser

```

### Запуск сервера
```bash
python manage.py runserver

```

## Основные страницы

- Главная страница: http://127.0.0.1:8000/
- Детали поста: http://127.0.0.1:8000/detail/<id>/
- Создание поста: http://127.0.0.1:8000/create/
- Редактирование поста: http://127.0.0.1:8000/update/<id>/
- Профиль пользователя: http://127.0.0.1:8000/profile


## Тестирование

```bash
python manage.py test blog

```

 