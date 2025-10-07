from django.contrib import admin
from .models import Blog, BlogComment

class BlogCommentInline(admin.TabularInline):
    model = BlogComment
    extra = 0
    readonly_fields = ('created_at',)
    fields = ('name', 'comment', 'created_at')

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'created_at', 'show_on_home', 'comment_count')
    list_filter = ('category', 'created_at', 'show_on_home')
    search_fields = ('title', 'content', 'category')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    inlines = [BlogCommentInline]
    
    fieldsets = (
        ('Əsas məlumat', {
            'fields': ('title', 'category', 'content', 'show_on_home')
        }),
        ('Şəkil', {
            'fields': ('image',)
        }),
        ('Tarix', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def comment_count(self, obj):
        return obj.comments.count()
    comment_count.short_description = 'Şərh sayı'


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'blog', 'created_at', 'comment_preview')
    list_filter = ('created_at', 'blog')
    search_fields = ('name', 'comment', 'blog__title')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Şərh məlumatları', {
            'fields': ('blog', 'name', 'comment')
        }),
        ('Tarix', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def comment_preview(self, obj):
        return obj.comment[:50] + '...' if len(obj.comment) > 50 else obj.comment
    comment_preview.short_description = 'Şərh önizləməsi'