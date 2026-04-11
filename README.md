# YouTrack MCP (read-only)

## Что делает продукт

Локальный **MCP-сервер** для Cursor (и других MCP-клиентов): читает и ищет тикеты **YouTrack** через REST API. Разрешены **только GET-запросы** — изменять задачи через этот сервер нельзя.

## Преимущества

- Безопасный режим **только чтение** для ассистента в IDE.
- Изолированное **виртуальное окружение** — не конфликтует с другими проектами.
- Настройка через **`.env`** (URL, токен, опционально область поиска).

## Установка

1. Создайте venv в папке проекта:

```powershell
cd mcp-youtrack
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Создайте **`.env`**:

| Переменная | Описание |
|------------|----------|
| `YOUTRACK_URL` | Базовый URL, напр. `https://your-company.youtrack.cloud` |
| `YOUTRACK_TOKEN` | Permanent token с правом чтения задач |
| `YOUTRACK_SCOPE_QUERY` | Опционально; по умолчанию `#{Support scope}` |

3. Запуск вручную (stdio):

```powershell
python server.py
```

**Подключение в Cursor:** Settings → MCP → сервер (stdio):

- **Command:** полный путь к `.venv\Scripts\python.exe`
- **Args:** `server.py`
- **Environment:** `YOUTRACK_URL`, `YOUTRACK_TOKEN` (и при необходимости `YOUTRACK_SCOPE_QUERY`)

Рабочая директория — корень **`mcp-youtrack`**.

Зависимости: см. **`requirements.txt`**. Каталог **`venv/`** в git не коммитить.

## Траблшутинг

| Проблема | Что проверить |
|----------|----------------|
| MCP не видит сервер | Путь к `python.exe`, что **cwd** = папка с `server.py`; переменные окружения заданы в настройках MCP. |
| 401 / 403 от YouTrack | Токен, срок действия, права на проект; корректность `YOUTRACK_URL` без лишнего `/`. |
| Пустые результаты | Запрос области `YOUTRACK_SCOPE_QUERY`; права токена на нужные проекты. |
| `ModuleNotFoundError` | Активирован ли venv, выполнен ли `pip install -r requirements.txt`. |
