from django.db import models

class Chef(models.Model):
    name = models.CharField(max_length=255, verbose_name="Имя")
    country = models.CharField(max_length=255, verbose_name="Страна")

    def __str__(self):
        return self.name
    
class Recipe(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    chef = models.ForeignKey(Chef, on_delete=models.CASCADE, related_name='recipes')
    cooking_time_minutes = models.PositiveIntegerField()

    def __str__(self):
        return self.title
    
class Ingredient(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ингредиент")
    quantity = models.CharField(max_length=255, verbose_name="Количество")
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients', verbose_name="Рецепт", blank=True, null=True)

    def __str__(self):
        return f"{self.name} — {self.quantity}"
    