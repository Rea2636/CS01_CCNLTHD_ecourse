from django.contrib import admin
from django.db.models import Count
from django.template.response import TemplateResponse
from django.utils.safestring import mark_safe
from courses.models import Category, Course, Lesson, Tag
from django.urls import path


class LessonAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'active', 'create_date', 'updated_date']
    search_fields = ['id', 'subject', 'content']
    search_help_text = 'Tìm kiếm bằng id, tên subject hoặc nội dung'
    list_filter = ['subject', 'create_date', 'active']


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'active', 'create_date', 'updated_date']
    search_fields = ['id', 'name']
    search_help_text = 'Tìm kiếm bằng id hoặc tên danh mục'
    list_filter = ['name', 'create_date', 'active']


class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'subject', 'category', 'active', 'create_date', 'updated_date']
    search_fields = ['id', 'subject', 'description']
    search_help_text = 'Tìm kiếm bằng id, tên khóa học hoặc mô tả'
    list_filter = ['subject', 'category', 'create_date', 'active']
    readonly_fields = ['image_view']

    def image_view(self, obj):
        if obj and obj.image:
            return mark_safe(f'<img src="/static/{obj.image.name}" width="200" />')
        return ''


class TagAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'active', 'create_date', 'updated_date']
    search_fields = ['id', 'name']
    search_help_text = 'Tìm kiếm bằng id hoặc tên tag'
    list_filter = ['name', 'create_date', 'active']

class MyAdminSite(admin.AdminSite):
    site_header = 'eCourseApp'

    def get_urls(self):
        return [
            path('stats/', self.stats_view)
        ] + super().get_urls()

    def stats_view(self, request):
        stats = Category.objects.annotate(count=Count('course__id')).values('id', 'name', 'count')

        return TemplateResponse(request, 'admin/stats.html', {
            'stats': stats
        })

admin_site = MyAdminSite()

# Register your models here.
admin_site.register(Category, CategoryAdmin)
admin_site.register(Course, CourseAdmin)
admin_site.register(Lesson, LessonAdmin)
admin_site.register(Tag, TagAdmin)