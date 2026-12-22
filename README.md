# مشروع تجريبي: النشر على Railway

صفحة واحدة تحفظ ملاحظات في قاعدة البيانات، وتعرض نوع القاعدة المستخدمة:
- في جهازك تظهر **sqlite**
- على Railway تظهر **postgresql**، وهذا يثبت إن الربط نجح

---

## 1. شغّله في جهازك أول

```bash
python -m venv venv
source venv/Scripts/activate
python -m pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```
افتح http://127.0.0.1:8000 واكتب ملاحظة.

---

## 2. ارفعه على GitHub (ريبو جديد خاص فيك)

1. في GitHub سوّ ريبو جديد فاضي باسم `testRailway`، بدون README.
2. في الطرفية داخل مجلد المشروع:
```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/sultanfalahalshahrani/testRailway.git
git push -u origin main
```

---

## 3. أنشئ المشروع في Railway

1. ادخل railway.com وسجّل بحساب GitHub.
2. اضغط **New Project** ثم **Deploy from GitHub repo**، واختر `testRailway`.
3. أضف قاعدة البيانات: **Create** ثم **Database** ثم **Add PostgreSQL**.

---

## 4. المتغيرات (Variables)

افتح خدمة الموقع، ثم **Variables**، ثم **Raw Editor**، والصق:

```
DJANGO_SECRET_KEY=حط_مفتاح_جديد
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=${{RAILWAY_PUBLIC_DOMAIN}}
DJANGO_CSRF_TRUSTED_ORIGINS=https://${{RAILWAY_PUBLIC_DOMAIN}}
PGDATABASE=${{Postgres.PGDATABASE}}
PGUSER=${{Postgres.PGUSER}}
PGPASSWORD=${{Postgres.PGPASSWORD}}
PGHOST=${{Postgres.PGHOST}}
PGPORT=${{Postgres.PGPORT}}
```

ولّد المفتاح من جهازك:
```bash
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
```

---

## 5. أوامر التشغيل

من خدمة الموقع افتح **Settings**، ثم قسم **Deploy**:

| الخانة | الأمر |
|---|---|
| Pre-Deploy Command | `python manage.py migrate` |
| Custom Start Command | `sh -c "python manage.py collectstatic --noinput && gunicorn config.wsgi --bind 0.0.0.0:$PORT"` |

---

## 6. الرابط العام

**Settings** ثم **Networking** ثم **Generate Domain**، وبعدها **Redeploy**.

افتح الرابط. إذا طلع لك **قاعدة البيانات: postgresql**، فمبروك، المشروع انرفع صح 🎉

---

## 7. جرّب النشر التلقائي

عدّل أي نص في `notes/templates/notes/home.html`، وبعدها:
```bash
git add .
git commit -m "change title"
git push
```
Railway بينشر التعديل لحاله خلال دقيقة أو دقيقتين.

---

## أشهر الأخطاء

| الخطأ | السبب والحل |
|---|---|
| `DisallowedHost` | `DJANGO_ALLOWED_HOSTS` فيه رابط غلط. تأكد إنك ولّدت الدومين وسويت Redeploy |
| `CSRF verification failed` | `DJANGO_CSRF_TRUSTED_ORIGINS` لازم يبدأ بـ `https://` |
| `DJANGO_SECRET_KEY غير موجود` | ما حطيت المتغير في Variables |
| الموقع يحوّل نفسه بلا نهاية | تأكد إن `DJANGO_DEBUG=False`، والإعدادات تتعامل مع بروكسي Railway |
| CSS ما يطلع | تأكد إن Start Command فيه `collectstatic` |
| `could not connect to server` | اسم خدمة القاعدة لازم يكون `Postgres` مثل ما هو في المتغيرات |

## وش كل ملف يسوي في النشر

| الملف | دوره |
|---|---|
| `requirements.txt` | Railway يثبّت منه المكتبات: **gunicorn** للسيرفر، **psycopg** لـ PostgreSQL، **whitenoise** لملفات CSS |
| `config/settings.py` | يقرأ كل الأسرار من المتغيرات. ويختار PostgreSQL إذا لقى `PGHOST`، وإلا يستخدم SQLite |
| `.gitignore` | يمنع رفع `.env` و`venv` و`db.sqlite3` |
| `.env.example` | نموذج للمتغيرات في جهازك |
