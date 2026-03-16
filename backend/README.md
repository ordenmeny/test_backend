### Установите uv (пакетный менеджер python)

### Установка зависимостей:
```
cd backend
```
```
uv sync
```

### Запуск fastapi-приложения:
```
uv run uvicorn fastapi_app.main:app --reload
```

### Запуск всего проекта через docker:
```
docker compose up -d
```

### Просмотр логов 
```
docker compose logs app
```