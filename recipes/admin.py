from django.contrib import admin
from .models import Chef, Recipe, Ingredient


class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 1


class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'chef', 'cooking_time_minutes')
    inlines = [IngredientInline]


admin.site.register(Chef)
admin.site.register(Ingredient)
