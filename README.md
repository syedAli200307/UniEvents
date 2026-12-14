# UniEvents – Campus Event and Society Management Portal

Software Project Management – Group-I – BS Computer Science (Evening)

**Status:** Sprint 0 (Inception) complete. Only the project environment is set up. User stories start in Sprint 1.

## Team
| Member | Roll no. | Role |
|---|---|---|
| Syed Umar Ali | 21252066 | Product Owner (whole term) + Developer, Scrum Master Sprint 3 |
| Farzam Anees | 21252172 | Scrum Master (Sprint 0) + Developer, Scrum Master Sprint 4 |
| Qazi Abdullah | 21252140 | Developer, Scrum Master Sprint 1 |
| Hasham | – | Developer, Scrum Master Sprint 2 |

## Tech stack
Python · Django · Django templates + Bootstrap 5 · PostgreSQL · qrcode / html5-qrcode · SMTP · free-tier hosting

## Local set-up
```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env         # then edit DB settings
python manage.py migrate
python manage.py runserver
```
If PostgreSQL is not installed yet, set `USE_SQLITE=True` in `.env` to start.

## Workflow
- `main` is protected: changes only through a pull request reviewed by one teammate.
- One branch per story: `feature/US-xx-short-name`.
- The backlog (32 user stories) lives on the GitHub Projects board; see `docs/UniEvents_Product_Backlog.csv`.

## Documents
Sprint 0 diagrams are in `docs/` (component diagram, ER diagram, 3 wireframes).
