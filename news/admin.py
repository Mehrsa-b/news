from django.contrib import admin
from news import models
# Register your models here.

admin.site.register(models.Category)
admin.site.register(models.City)
admin.site.register(models.Post)



