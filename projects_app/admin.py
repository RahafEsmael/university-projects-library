from django.contrib import admin
# استيراد الجداول من ملف الـ models في نفس المجلد
from .models import Department, Project

# تسجيل الجداول لتظهر في لوحة التحكم بشكل مرتب
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'project_category') # لعرض الأعمدة في اللوحة

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'supervisor_name', 'project_type', 'environment_used')