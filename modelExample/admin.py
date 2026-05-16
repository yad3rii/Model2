from django.contrib import admin
from .models import Product, Project, Task



class TaskInline(admin.TabularInline):
    model = Task
    extra = 1  # Number of extra forms to display
    fields = ('name', 'description')  # Fields to display in the inline form

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Display the name, price, and created_at fields in the admin list view
    list_display = ('name', 'price', 'created_at')
    # Allow filtering by the created_at field
    list_filter = ('created_at',)
    # Enable search functionality for the name and description fields
    search_fields = ('name', 'description')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    inlines = [TaskInline]  # Include the Task inline in the Project admin view

    def display_progress(self, obj):
        return f"{obj.progress}%"
    
    display_progress.short_description = 'Progress'

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'description')
