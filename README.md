# TadbirHub — Django yakuniy loyihasi

Tadbirlarni ko‘rish, qo‘shish, tahrirlash va ularga ro‘yxatdan o‘tish uchun
oddiy Django veb-ilovasi. Loyiha 14–15-hafta yakuniy topshirig‘i talablari
asosida yig‘ilgan.

## 1. Loyiha rejasi

**Mavzu:** Tadbirlar platformasi (EventHub / TadbirHub).

### Modellar

| Model | Vazifasi | Bog‘lanish |
| --- | --- | --- |
| `Category` | Tadbir mavzusi/kategoriyasi | `Event` bilan `ForeignKey` |
| `Event` | Tadbir nomi, sanasi, joyi, tavsifi, rasmi | `Category`, `User` bilan bog‘langan |
| `Registration` | Foydalanuvchining tadbirga yozilishi | `Event` va `User` ga `ForeignKey` |

`Event` va `Category` — kamida 2 ta bog‘liq model talabini bajaradi.
`Registration` esa autentifikatsiyani amaliy ma’noda ishlatadi.

### Sahifalar

- `/` — tadbirlar ro‘yxati, qidiruv va kategoriya bo‘yicha filtr
- `/events/<id>/` — tadbir haqida to‘liq ma’lumot
- `/events/new/` — yangi tadbir qo‘shish (himoyalangan)
- `/events/<id>/edit/` — tadbirni tahrirlash (himoyalangan)
- `/events/<id>/delete/` — tadbirni o‘chirish (himoyalangan)
- `/categories/` — kategoriyalar ro‘yxati
- `/categories/<id>/` — kategoriyaga tegishli tadbirlar
- `/accounts/register/` — ro‘yxatdan o‘tish
- `/accounts/login/` — kirish
- `/accounts/logout/` — chiqish (POST)
- `/admin/` — Django admin paneli
- `/about/` — universitet, muallif, rasm va video (static fayllar)
- `/api/events/`, `/api/categories/` — DRF API (bonus)

### Foydalanuvchi rollari

| Rol | Huquqlari |
| --- | --- |
| Mehmon | Tadbirlar va kategoriyalarni ko‘radi, ro‘yxatdan o‘tadi/kirishi mumkin |
| Login qilgan foydalanuvchi | Tadbir qo‘shadi, tahrirlaydi, o‘chiradi, tadbirga yoziladi |
| Admin (superuser) | Barcha model va foydalanuvchilarni admin panelda boshqaradi |

## 2. Texnologiyalar

- Python 3.13, Django 6.1
- Django REST Framework (bonus API)
- Pillow (`ImageField` uchun)
- SQLite
- pytest + pytest-django
- HTML, CSS (Space Grotesk + Manrope, dark theme, responsive dizayn)
- Static fayllar: banner, JDU logotipi, profil rasmi, video va CSS

## 3. Loyiha tuzilishi

```
Django/
├── config/              # settings, asosiy urls
├── events/
│   ├── models.py        # Category, Event, Registration
│   ├── forms.py         # EventForm, LoginForm, RegisterForm
│   ├── views.py         # CRUD, auth, kategoriyalar
│   ├── urls.py          # app URLlari
│   ├── api.py           # DRF ViewSetlar
│   ├── serializers.py   # DRF serializerlar
│   ├── admin.py         # modellar admin panelda
│   ├── templates/       # base, tadbirlar, kategoriyalar, auth, about
│   └── tests/           # pytest testlari
├── static/              # STATICFILES_DIRS
│   ├── css/style.css
│   ├── images/banner.jpg, jdu-logo.svg, profile.jpg, video-poster.jpg
│   └── video/intro.mp4
├── media/               # yuklangan rasmlar (gitignore)
├── pytest.ini
├── requirements.txt
└── manage.py
```

## 4. Static fayllar (10-hafta)

`config/settings.py` da sozlangan:

```python
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

`static/` papkasidagi fayllar:

| Fayl | Vazifasi |
| --- | --- |
| `css/style.css` | Butun sayt dizayni |
| `images/banner.jpg` | Bosh sahifadagi katta banner foni |
| `images/jdu-logo.svg` | JDU logotipi va favicon |
| `images/profile.jpg` | Muallifning shaxsiy surati (hozircha placeholder) |
| `images/video-poster.jpg` | Video uchun poster |
| `video/intro.mp4` | 5 soniyalik qisqa tanishtiruv videosi |

Shablonlarda `{% load static %}` va `{% static '...' %}` ishlatiladi:

```django
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}" />
<img src="{% static 'images/jdu-logo.svg' %}" alt="JDU" />
<video controls poster="{% static 'images/video-poster.jpg' %}">
  <source src="{% static 'video/intro.mp4' %}" type="video/mp4" />
</video>
```

> **Muhim:** `static/images/profile.jpg` — vaqtinchalik avatar. Uni o‘zingizning
> shaxsiy suratingiz bilan bir xil nomda almashtiring (tavsiya: 600×600 px).

## 5. YouTube video

Bosh sahifada va `/about/` sahifasida tadbirlar haqidagi YouTube video
joylashtirilgan:

- Havola: <https://youtu.be/o25tU5iKmX8>
- Embed: `https://www.youtube-nocookie.com/embed/o25tU5iKmX8`
- Bosh sahifada `iframe`, `/about/` sahifasida esa tashqi havola tugmasi

## 6. O‘rnatish va ishga tushirish

```powershell
# Virtual muhit (ixtiyoriy)
python -m venv .venv
.venv\Scripts\activate

# Kutubxonalar
pip install -r requirements.txt

# Migratsiyalar
python manage.py migrate

# Admin foydalanuvchi
python manage.py createsuperuser

# Serverni ishga tushirish
python manage.py runserver
```

Brauzerda: <http://127.0.0.1:8000/>

## 7. Testlar

```powershell
python -m pytest
```

Testlar model, CRUD view, autentifikatsiya, API va static fayllarni qamrab
oladi. `pytest.ini` da `DJANGO_SETTINGS_MODULE=config.settings` sozlangan.

## 8. API (bonus)

| Metod | Endpoint | Vazifasi |
| --- | --- | --- |
| GET | `/api/events/` | Tadbirlar ro‘yxati |
| POST | `/api/events/` | Yangi tadbir |
| GET | `/api/events/<id>/` | Bitta tadbir |
| PUT/PATCH | `/api/events/<id>/` | Tahrirlash |
| DELETE | `/api/events/<id>/` | O‘chirish |
| GET | `/api/categories/` | Kategoriyalar ro‘yxati |
| GET | `/api/categories/<id>/` | Bitta kategoriya |

## 9. Git

Loyiha Git bilan boshqariladi. `.gitignore` da `db.sqlite3`, `media/`,
`__pycache__/`, virtual muhit va test keshlari istisno qilingan.

```powershell
git add .
git commit -m "Yakuniy loyiha: CRUD, autentifikatsiya, API va testlar"
git push origin main
```


