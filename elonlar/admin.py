from django.contrib import admin
from django.utils.safestring import mark_safe
from django.db import models
from django import forms

from .models import Category, Elon, Comment, ElonMark, Author

admin.site.site_header = "Elonlar"
admin.site.site_title = "Elon Tv"

# admin.site.login_template = 'login/login.html'
# admin.site.logout_template = 'login/logout.html'

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    exclude = ('user',)
    formfield_overrides = {
        models.TextField:{
            'widget': forms.Textarea(attrs={
                'row': 3,
                'cols': 50,
            })
        }
    }

@admin.register(Elon)
class ElonAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'category', 'created', 'get_image']
    list_display_links = ('title',)
    list_filter = ['category', 'created']
    list_editable = ['price', 'category']
    search_fields = ['category__name', 'title', 'price']
    list_per_page = 10
    search_help_text = "Nom, narxi yoki kategoriya bo'yicha qidiring"
    readonly_fields = ['created']
    inlines = [
        CommentInline
    ]
    fieldsets = [
        ('Asosiy', {
            'fields': ['title', 'description']
        }),
        ('Narx', {
            'fields': ['price'],
            'description': 'Narx'
        }),
        ('Medialar', {
            'fields': ['image']
        }),
        ('Boshqa ma\'lumotlar', {
            'fields': ['category', 'author', 'created']
        }),
    ]

    @admin.display(description='Rasmi')
    def get_image(self, elon):
        if elon.image:
            return mark_safe(f"<img src='{elon.image.url}' width='150px' style='border-radius: 10px'>")
        else:
            return '-'

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)
        for obj in instances:
            if not obj.user:
                obj.user = request.user
            obj.save()
        formset.save_m2m()

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(ElonMark)
class ElonMarkAdmin(admin.ModelAdmin):
    pass

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    pass