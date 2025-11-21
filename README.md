# Movie Platforma

## Loyihaning maqsadi
Movie platforma – foydalanuvchilar film ma’lumotlarini ko‘rishi, izoh qoldirishi, baholashi va yangi filmlar haqida xabar olishi mumkin bo‘lgan onlayn kinolar platformasi.  
Admin foydalanuvchi esa barcha ma’lumotlarni boshqarishi, foydalanuvchilar va kontentni nazorat qilishi mumkin.

## Texnologiyalar
- Python 3.14+
- Django 5.2
- Django REST Framework
- SQLite (ma’lumotlar bazasi)
- JWT Authentication (Simple JWT)
- DRF-YASG (Swagger & Redoc)
- Django Filters (Filter, Search, Ordering)
- SMTP email (Gmail)
- Unit Testing (Django TestCase & APITestCase)

## Modelar va Ularning Vazifalari
| Model | Tavsif |
|-------|--------|
| `User` | Foydalanuvchi ma’lumotlari (username, email, password, is_staff, va boshqalar) |
| `Movie` | Filmlar ma’lumotlari (title, description, release_year, duration, director, country, actors, genre, trailer_link) |
| `Genre` | Film janrlari |
| `Actor` | Film aktyorlari |
| `Comment` | Foydalanuvchi izohlari |
| `Rating` | Film bahosi (1–5 yulduz) |
| `Like` | Film yoki izohga like/dislike |
| `UsefulFun` | Foydali yoki qiziqarli deb belgilash |
| `SavedMovie` | Foydalanuvchi saqlagan filmlar |
| `Tag` | Film teglar |

## Serializerlar
- `MovieSerializer` – Movie modelini API orqali o‘qish va yozish uchun.
- `CommentSerializer` – Comment yaratish va ko‘rsatish uchun.
- `RatingSerializer` – Baholarni olish va yuborish uchun.
- `UserSerializer` – Foydalanuvchi ma’lumotlarini CRUD qilish uchun.
- `LikeSerializer`, `UsefulFunSerializer`, `SavedMovieSerializer`, `TagSerializer` – tegishli model ma’lumotlarini API orqali boshqarish uchun.

## Viewlar va API Endpointlar
| Endpoint | Maqsad | Permission |
|----------|--------|-----------|
| `/api/users/` | Foydalanuvchilar CRUD | Auth |
| `/api/movies/` | Filmlar CRUD | Auth / Admin |
| `/api/comments/` | Izohlar | Auth |
| `/api/ratings/` | Baholar | Auth |
| `/api/likes/` | Like/Dislike | Auth |
| `/api/usefulfun/` | Foydali/Qiziqarli | Auth |
| `/api/savedmovies/` | Saqlangan filmlar | Auth |
| `/api/tags/` | Taglar | Auth |
| `/swagger/` | Swagger UI | Public |
| `/redoc/` | Redoc UI | Public |

### Permissions
- `IsAdminOrReadOnly`: GET metodlari hammaga, POST/PUT/DELETE faqat admin.
- `IsAuthenticatedOrReadOnly`: GET metodlari hammaga, yozish faqat ro‘yxatdan o‘tgan foydalanuvchiga.
- `AllowAny`: hammaga ruxsat.

### Filter, Search va Pagination
- **Filterlar:** janr, aktyor, tag, release_year  
- **Search:** film title, director  
- **Ordering:** release_year, duration  
- **Pagination:** har sahifada 5 ta film

## Loyihani ishga tushirish

### Virtual environment yaratish
```bash
python -m venv env
# Linux / Mac
source env/bin/activate
# Windows
env\Scripts\activate

git clone <https://github.com/muhammadmusoabdukadirov>
cd movie