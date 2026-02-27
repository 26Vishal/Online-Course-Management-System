from django.contrib import admin
from .models import Category, Course, Module, Lecture

admin.site.register(Category)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'category', 'price', 'is_published')
    list_filter = ('is_published', 'category')
    search_fields = ('title', 'description')

admin.site.register(Module)
admin.site.register(Lecture)
