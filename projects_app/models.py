from django.db import models

# 1. جدول تعريف الأقسام
class Department(models.Model):
    # الـ id بينشأ تلقائي في دجانغو كـ Primary Key
    name = models.CharField(max_length=100, verbose_name="اسم القسم")
    project_category = models.CharField(max_length=100, blank=True, null=True, verbose_name="تصنيف المشروع")

    def __str__(self):
        return self.name

# 2. جدول تفاصيل المشاريع
class Project(models.Model):
    title = models.CharField(max_length=200, verbose_name="عنوان المشروع")
    supervisor_name = models.CharField(max_length=150, verbose_name="الدكتور المشرف")
    
    # ملف الـ PDF
    documentation = models.FileField(upload_to='projects/docs/', blank=True, null=True, verbose_name="ملف البي دي إف")
    
    # حقل عدد التحميلات الافتراضي يبدأ من 0
    download_count = models.IntegerField(default=0, verbose_name="عدد التحميلات")
    
    # ربط المشروع بالقسم (معرف القسم - Foreign Key)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name="معرف القسم")
    
    # الحقول الجديدة المضافة في المخطط
    project_type = models.CharField(max_length=50, choices=[('فصلي', 'فصلي'), ('تخرج', 'تخرج')], verbose_name="نوع المشروع")
    environment_used = models.CharField(max_length=200, verbose_name="بيئة العمل المستخدمة")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title