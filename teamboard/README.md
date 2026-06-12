# TeamBoard — B2B Knowledge Base API

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata knowledge_base/fixtures/kb_seed.json
python manage.py runserver
```

## Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/auth/register/` | None | Register company + auto-generate api_key |
| POST | `/api/auth/login/` | None | Login → JWT + api_key |
| POST | `/api/auth/kb/query/` | JWT Bearer | Search knowledge base |
| GET  | `/api/admin/kb-summary/` | JWT (Admin role) | Platform usage stats |

## Quick Test

### 1. Register
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"acme","password":"pass123","company_name":"Acme Corp","email":"acme@test.com"}'
```

### 2. Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"acme","password":"pass123"}'
```

### 3. Query KB (use access token from login)
```bash
curl -X POST http://localhost:8000/api/auth/kb/query/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"search":"how to use select_related"}'
```

### 4. Create Admin + test summary
```python
# In Django shell: python manage.py shell
from django.contrib.auth.models import User
from auth_api.models import Company
u = User.objects.create_user('admin_user', 'admin@test.com', 'pass123')
Company.objects.filter(user=u).update(role='ADMIN')
```
Then login as admin_user and hit:
```bash
curl http://localhost:8000/api/admin/kb-summary/ \
  -H "Authorization: Bearer <admin_access_token>"
```

## Project Structure
```
teamboard/
├── auth_api/
│   ├── models.py        # Company model
│   ├── signals.py       # post_save → auto api_key generation
│   ├── serializers.py   # Register + Login serializers
│   ├── views.py         # RegisterView, LoginView
│   └── urls.py          # /register/, /login/, /kb/query/
├── knowledge_base/
│   ├── models.py        # APIKey (KB entries), Query (logs)
│   ├── permissions.py   # IsAdminCompany permission class
│   ├── views.py         # KBQueryView, KBSummaryView
│   ├── fixtures/        # kb_seed.json — 10 sample KB entries
│   └── urls.py          # /kb-summary/
└── teamboard/
    ├── settings.py      # JWT + DRF config
    └── urls.py          # Root URL conf
```
