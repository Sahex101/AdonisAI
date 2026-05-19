# AdonisAI – Copilot Instructions

## Project Overview

AdonisAI is a Python-based personal AI assistant delivered via a Telegram bot. It integrates with calendar services (Google Calendar, iCloud CalDAV, or a mock provider) and uses external AI APIs (OpenRouter or HuggingFace) for natural language understanding. The bot targets German-speaking users and also operates in English.

## Architecture

```
run.py / src/main.py          # Entry points; load .env, apply SSL patch, start bot
src/bot/telegram_bot.py       # Core bot loop; routes Telegram messages to handlers
src/ai/
  ai_client.py                # Factory: get_ai_provider() returns openrouter or hf
  openrouter_provider.py      # Preferred provider (GPT-3.5 via openrouter.ai)
  hf_provider.py              # Fallback provider (Hugging Face)
src/calendar/
  calendar_client.py          # Abstract base class CalendarClient + CalendarEvent
  factory.py                  # create_calendar_provider() reads CALENDAR_PROVIDER env var
  google_provider.py          # Google Calendar OAuth2
  icloud_provider.py          # iCloud via CalDAV
  mock_provider.py            # In-memory mock for local development (default)
src/utils/
  context_manager.py          # Per-user in-memory chat history (last 10 msgs, 30-min TTL)
  nlp_utils.py                # detect_command_type(), parse_event_from_text() – German NLP
  ssl_patch.py                # Disables SSL verification (Zscaler/corporate firewall workaround)
src/storage/
  interaction_logger.py       # Logs interactions to SQLite
  context_store.py            # Persistent context across restarts
```

**Data flow:** Telegram message → `telegram_bot.py` → `detect_command_type()` decides intent → AI provider generates response and/or `CalendarClient` performs CRUD → reply sent back.

**Provider pattern:** Both AI and Calendar layers use factory functions that read env vars, returning a provider that implements the abstract interface. To add a new provider, subclass `AIProvider` or `CalendarClient` and register in the factory.

## Running the Bot

```bash
cp .env.example .env      # Fill in TELEGRAM_BOT_TOKEN and OPENROUTER_API_KEY at minimum
pip install -r requirements.txt
python run.py             # or: python src/main.py
```

`data/` and `logs/` directories are created automatically on first run.

## Testing

```bash
# Run all tests
pytest

# Run a single test file
pytest tests/test_calendar_client.py

# Run with coverage
pytest --cov=src tests/

# Verbose output
pytest -v
```

The mock calendar provider (`CALENDAR_PROVIDER=mock`) is active by default and requires no external credentials — use it for all local development and tests.

## Key Conventions

- **Bilingual code**: Comments and docstrings are mixed German/English. New code should match the style of the file being edited (don't force one language).
- **Commit messages**: Follow conventional commits — `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
- **Admin guard**: Use the `@admin_only` decorator (defined in `telegram_bot.py`) for any command that should be restricted to `ADMIN_USER_ID`.
- **SSL patch**: `ssl_patch.py` must be imported and called before any network call. It is applied at startup in `main.py`; don't remove or bypass it.
- **Calendar abstraction**: Never call a calendar provider directly — always go through `create_calendar_provider()` from `src/calendar/factory.py`. Keep the `CalendarEvent` dataclass as the shared transport type between layers.
- **Context window**: `ContextManager` is in-memory and keyed by Telegram `user_id` (int). `PersistentContextStore` in `src/storage/context_store.py` handles persistence across restarts.
- **Environment variables**: All secrets and provider choices live in `.env`. The canonical reference is `.env.example`. Never commit `.env`.

## Environment Variables (key ones)

| Variable | Purpose |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Required. From @BotFather. |
| `OPENROUTER_API_KEY` | Required for AI responses. |
| `AI_PROVIDER` | `openrouter` (default) or `huggingface` |
| `CALENDAR_PROVIDER` | `mock` (default), `google`, or `icloud` |
| `ADMIN_USER_ID` | Telegram user ID for `/shutdown` and other admin commands |

## Corporate Network Note

Real calendar providers (Google, iCloud) are blocked by corporate firewalls using SSL inspection (Zscaler). `ssl_patch.py` handles this automatically. Use `CALENDAR_PROVIDER=mock` when behind such a firewall.
