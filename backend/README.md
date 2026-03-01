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

### Запуск docker (пока только для запуска redis):
```
docker compose --env-file backend/.env up -d
```