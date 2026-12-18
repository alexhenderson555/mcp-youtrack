# YouTrack MCP · Поиск и разбор обращений

Сервер даёт ИИ-ассистенту доступ к задачам YouTrack через REST API. Он выполняет только запросы GET. Изменения статусов, отправка ответов и редактирование задач остаются у пользователя.

[Реализация](server.py) · [Зависимости](requirements.txt) · [Об авторе](https://alexeyfeskov.cv/?lang=ru#experience)

## Пример разбора

> Найди похожие обращения по тексту ошибки. Для каждого укажи, что проверили и чем закончилось расследование. Отдельно перечисли предположения, которые ещё нужно проверить.

| Шаг | Инструмент сервера | Что получит ассистент |
| --- | --- | --- |
| 1 | `get_ticket_details` | Описание исходного обращения |
| 2 | `get_ticket_comments` | История проверок и уточнений |
| 3 | `search_tickets` | Похожие задачи по ключевым словам |
| 4 | `list_scope_tickets` | Список задач в настроенной области |

Пример не содержит клиентских данных. Ограничьте доступ токена нужными проектами и проверьте, какие данные разрешено передавать вашему ИИ-клиенту.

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
