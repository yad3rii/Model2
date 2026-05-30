from django.db import models


class Reader(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    email = models.EmailField(verbose_name="Email")
    registration_date = models.DateField(verbose_name="Дата запису до бібліотеки")

    class Meta:
        verbose_name = "Читач"
        verbose_name_plural = "Читачі"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    author = models.CharField(max_length=150, verbose_name="Автор")
    publication_year = models.PositiveIntegerField(verbose_name="Рік видання")
    style = models.CharField(max_length=100, verbose_name="Стиль")
    publisher = models.CharField(max_length=150, verbose_name="Видавництво")
    reader = models.ForeignKey(
        Reader,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="books",
        verbose_name="Книга у читача"
    )

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self):
        return self.title

    @property
    def is_available(self):
        return self.reader is None