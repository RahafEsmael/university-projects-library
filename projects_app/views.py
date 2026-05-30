from django.shortcuts import render

def home(request):
    return render(request, 'index.html')
    from django.shortcuts import render

# دالة الصفحة الرئيسية القديمة
def home(request):
    return render(request, 'index.html')

from django.shortcuts import render
from .models import Project  # <-- هذا السطر السحري لجلب جدول المشاريع

# دالة الصفحة الرئيسية
def home(request):
    return render(request, 'index.html')

# دالة صفحة البرمجيات المحدثة
def software(request):
    # 1. جلب كل المشاريع المخزنة في قاعدة البيانات
    projects = Project.objects.all()
    
    # 2. إرسال المشاريع داخل "السلة" (Context) إلى صفحة الـ HTML
    return render(request, 'software.html', {'projects': projects})
