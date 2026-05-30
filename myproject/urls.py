from django.contrib import admin
from django.urls import path
from projects_app import views  # استيراد الـ views من تطبيقك

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # هذا السطر يربط الرابط الرئيسي بصفحة index
]
from django.contrib import admin
from django.urls import path
from projects_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('software/', views.software, name='software_page'), # أضف هذا السطر هنا بالظبط
]
