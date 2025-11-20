from django.contrib import admin
from .models import Category, PetnewsPost
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    list_display=('id','title')
    list_display_links=('id','title')

class PetnewsPostAdmin(admin.ModelAdmin):
    list_display=('id','title')
    list_display_links=('id','title')

admin.site.register(Category,CategoryAdmin)
admin.site.register(PetnewsPost,PetnewsPostAdmin)