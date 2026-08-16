from django.contrib import admin
from .models import *


class LinkInline(admin.TabularInline):
    model = Link
    extra = 1


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')

    prepopulated_fields = {'slug': ('title',)}
    inlines = [LinkInline]
