# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Run all tests
python manage.py test tests

# Run a single test case
python manage.py test tests.UndeliveredTestCase

# Run with coverage
coverage run manage.py test tests
coverage report

# Apply migrations (for development/CI)
python manage.py migrate
```

## Architecture

**django-chat** is a reusable Django app providing a simple chat system. The core is in the `chat/` directory; `tests/` is a standalone Django project used to test the app.

### Models (`chat/models.py`)

Three models form the data layer:

- **Room** — a chat room with a name and M2M relation to `User` (via `users`). Uses `CreatedMixin` from `django-extra-tools` for `created_at` / `created_by`.
- **Message** — a message in a room with `sender`, `message` text, and `created_at`. Has a custom manager (`MessageManager`) providing a `MessageQuerySet`.
- **MessageDelivery** — tracks per-user delivery of each message (`message`, `receiver`, `delivered_at`). Created automatically via a post-save signal on `Message` for every room member except the sender. A null `delivered_at` means undelivered.

### Key patterns

- **Signal-driven delivery tracking**: `post_save` on `Message` creates `MessageDelivery` rows for all room users except the sender.
- **Custom QuerySet** (`chat/query.py`): `MessageQuerySet.undelivered(to=None)` filters messages with at least one undelivered delivery. Pass a user id via `to=` to scope to a specific recipient.
- **Manager compatibility** (`chat/manager.py`): `MessageManager` wraps `MessageQuerySet` with a compatibility shim for Django < 1.7.
- **django-extra-tools** dependency provides `CreatedMixin` (`created_at` + `created_by`) and `CreatedAtMixin` (`created_at` only) used in models.

### Test project (`tests/`)

The `tests/` directory is a minimal Django project (settings, urls, manage.py at root) whose sole purpose is running the app's test suite. `tests/fixtures/undelivered.yaml` provides 5 users, 2 rooms, and 3 messages to test the `undelivered()` queryset.

## Dependencies

- `django>=1.4`
- `django-extra-tools>=0.3.0`
- Test extras: `pyyaml` (fixture parsing), `coveralls`, `south` (legacy Django < 1.7 migration support)
