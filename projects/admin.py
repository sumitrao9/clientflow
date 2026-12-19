from django.contrib import admin

from projects.models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["name", "client", "status", "owner", "created_at"]
    list_filter = ["status", "created_at"]
    search_fields = ["name", "client__name"]
    raw_id_fields = ["owner", "client"]
