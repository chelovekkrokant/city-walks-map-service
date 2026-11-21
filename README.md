# City walks map service

Веб-сервис для создания, трекинга и аналитики городских пеших прогулок и маршрутов. Проект включает интерактивную карту, интеграцию с геоданными OpenStreetMap, хранение графовых связей и расчет статистики активности пользователей.

---

## Стек технологий

- **Backend**: Python 3, FastAPI, Uvicorn, Pydantic
- **База данных & Графы**: Neo4j
- **Frontend**: JavaScript, HTML5, CSS, Vue
- **Инфраструктура**: Docker, Docker Compose

---

## Структура проекта

```text
├── backend/            # FastAPI сервис (роутеры, контроллеры, OSM-парсеры)
│   ├── routers/        # Маршруты API (walks, routes, pois, auth, tiles)
│   ├── scripts/        # Скрипты импорта и сидирования геоданных
│   └── main.py         # Точка входа API
├── frontend/           # Клиентская часть (интерактивная карта, дашборды)
└── docker-compose.yml  # Оркестрация бэкенда, фронтенда и базы данных

```

---

## Быстрый запуск

1. Склонируйте репозиторий:
```bash
git clone [https://github.com/chelovekkrokant/city-walks-map-service.git](https://github.com/chelovekkrokant/city-walks-map-service.git)
cd city-walks-map-service

```


2. Соберите и запустите сервисы:
```bash
docker compose down -v && docker compose up -d --build

```


3. Откройте приложение в браузере:
`http://127.0.0.1:5678/index.html`
4. Тестовая учетная запись:
* **Email**: `testuser@example.com`
* **Пароль**: `test123`
