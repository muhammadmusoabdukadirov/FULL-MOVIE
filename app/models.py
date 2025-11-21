from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True, verbose_name="Email manzili")
    theme = models.CharField(max_length=10, choices=[('light','Light'),('dark','Dark')],
        default='light', verbose_name="Platforma mavzusi",
        help_text="Foydalanuvchi platforma uchun Light yoki Dark theme tanlaydi"
    )

    class Meta:
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"

    def __str__(self):
        return self.username


class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Janr nomi")
    description = models.TextField(blank=True, null=True, verbose_name="Janr haqida izoh")

    class Meta:
        verbose_name = "Janr"
        verbose_name_plural = "Janrlar"

    def __str__(self):
        return self.name


class Actor(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ism")
    last_name = models.CharField(max_length=50, verbose_name="Familiya")
    dob = models.DateField(blank=True, null=True, verbose_name="Tug'ilgan sana")

    class Meta:
        verbose_name = "Aktyor"
        verbose_name_plural = "Aktyorlar"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Film nomi")
    description = models.TextField(verbose_name="Film tavsifi")
    release_year = models.IntegerField(verbose_name="Chiqarilgan yil")
    duration = models.IntegerField(verbose_name="Davomiyligi (daqiqa)", help_text="Filmdagi davomiylik minutlarda")
    genre = models.ManyToManyField(Genre, related_name='movies', verbose_name="Janrlar")
    actors = models.ManyToManyField(Actor, related_name='movies', verbose_name="Aktyorlar")
    director = models.CharField(max_length=100, verbose_name="Rejissyor")
    country = models.CharField(max_length=50, verbose_name="Davlat")
    trailer_link = models.URLField(blank=True, null=True, verbose_name="Trailer linki")

    class Meta:
        verbose_name = "Film"
        verbose_name_plural = "Filmlar"

    def __str__(self):
        return self.title


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments', verbose_name="Film")
    text = models.TextField(verbose_name="Izoh matni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Chiqarilgan sana")

    class Meta:
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='ratings', verbose_name="Film")
    value = models.IntegerField(verbose_name="Baho", help_text="1-5 yulduz yoki 0/1 (yoqdi/yoqmadi)")

    class Meta:
        verbose_name = "Baholash"
        verbose_name_plural = "Baholashlar"

    def __str__(self):
        return f"{self.user.username} - {self.movie.title} : {self.value}"


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Film")
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Izoh")
    is_like = models.BooleanField(default=True, verbose_name="👍/👎", help_text="True = 👍, False = 👎")

    class Meta:
        verbose_name = "Like/Dislike"
        verbose_name_plural = "Like/Dislike lar"

    def __str__(self):
        target = self.movie.title if self.movie else self.comment.text[:20]
        return f"{self.user.username} - {target} : {'👍' if self.is_like else '👎'}"


class UsefulFun(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, verbose_name="Film")
    type = models.CharField(max_length=10, choices=[('useful','Foydali'),('fun','Qiziqarli')],
        verbose_name="Tur",
        help_text="Foydalanuvchi filmni foydali yoki qiziqarli deb belgilaydi"
    )

    class Meta:
        verbose_name = "Foydali/Qiziqarli"
        verbose_name_plural = "Foydali/Qiziqarli lar"

    def __str__(self):
        return f"{self.user.username} - {self.movie.title} : {self.type}"


class SavedMovie(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, verbose_name="Film")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Saqlangan sana")

    class Meta:
        verbose_name = "Saqlangan film"
        verbose_name_plural = "Saqlangan filmlar"

    def __str__(self):
        return f"{self.user.username} - {self.movie.title}"


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="Tag nomi")
    movies = models.ManyToManyField(Movie, related_name='tags', verbose_name="Filmlar")

    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Taglar"

    def __str__(self):
        return self.name
