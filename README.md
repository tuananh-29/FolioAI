# Folio AI — bản thiết kế lại (Django + Templates + CSS)

## Chạy
    pip install -r requirements.txt
    python manage.py makemigrations portfolio_app && python manage.py migrate
    python manage.py seed_data
    python manage.py runserver
hoặc `docker compose up --build` (như cũ).

Tài khoản demo: `lianaphan` / `demo123456`. Đặt `GEMINI_API_KEY` để bật Gemini. Model mặc định `gemini-3.8-flash`, đổi bằng biến `GEMINI_MODEL` nếu cần.

## Cấu trúc theo chức năng (portfolio_app/)
| Chức năng | views/ | forms/ | urls/ | templates/ |
|---|---|---|---|---|
| Landing | landing.py | | landing.py | landing/ |
| Đăng nhập / đăng ký | auth.py | auth.py | auth.py | auth/ |
| Dashboard | dashboard.py | | core.py | dashboard/ |
| Portfolio Editor | editor.py | | workspace.py | editor/ |
| Thông tin cá nhân | profile.py | profile.py | workspace.py | profile/ |
| Projects / Skills / Certificates | projects.py, skills.py, certificates.py (khung chung crud.py) | content.py | workspace.py | projects/, skills/, certificates/ |
| AI Assistant | ai_assistant.py | assistant.py | ai.py | ai_assistant/ |
| AI Review & SEO | seo.py, htmx.py | seo.py | ai.py, htmx.py | seo/, editor/partials/ |
| Template Gallery | templates_gallery.py | | insights.py | templates_gallery/, themes/ |
| Analytics | analytics.py | | insights.py | analytics/ |
| Version History | versions.py, htmx.py | | insights.py | versions/ |
| Settings | settings_page.py | settings.py | insights.py | settings/ |

Models: `models/` (user, portfolio, content, versioning, analytics) — nội dung model giữ nguyên, không cần migration mới.
Services: `services/` (snapshots, ai_review, seo, assistant) — logic Snapshot/Restore, Gemini review và SEO score giữ nguyên.
CSS: `static/css/` (tokens, components, landing, app, themes).

## URL cũ được giữ nguyên
`/`, `/preview-frame/`, `/u/<slug>/`, `/sitemap.xml`, `/htmx/*` (cùng tên view và name).
URL mới: `/home/`, `/accounts/login|register|logout/`, `/editor/`, `/profile/`, `/projects/`, `/skills/`,
`/certificates/`, `/ai/`, `/seo/`, `/gallery/`, `/analytics/`, `/versions/`, `/settings/`.
