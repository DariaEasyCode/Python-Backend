from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Post, Comment, Profile

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    fields = ('author', 'text', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')
    can_delete = True
    show_change_link = True

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author_name', 'category', 'status', 'views_count', 'created_at')
    list_display_links = ('title',)
    list_editable = ('status',)
    list_filter = ('status', 'category', 'author', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    list_select_related = ('author', 'category')
    date_hierarchy = 'created_at'
    readonly_fields = ('views_count', 'created_at', 'updated_at')
    save_on_top = True
    fieldsets = (
        ('Основное', {
            'fields': ('title', 'content', 'author', 'category')
        }),
        ('Дополнительно', {
            'fields': ('status', 'views_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    actions = ['make_published', 'make_draft']
    inlines = [CommentInline]

    def author_name(self, obj):
        return obj.author.username
    author_name.short_description = 'Автор'
    author_name.admin_order_field = 'author__username'

    def make_published(self, request, queryset):
        queryset.update(status=Post.PUBLISHED)
    make_published.short_description = "Опубликовать выбранные посты"

    def make_draft(self, request, queryset):
        queryset.update(status=Post.DRAFT)
    make_draft.short_description = "Перевести в черновики"

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'post', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('text',)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'user_email', 'birth_date', 'has_avatar')
    list_filter = ('birth_date',)
    search_fields = ('user__username', 'user__email', 'bio')
    raw_id_fields = ('user',)
    fieldsets = (
        ('Пользователь', {
            'fields': ('user',)
        }),
        ('Информация', {
            'fields': ('bio', 'birth_date', 'avatar')
        }),
    )

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'
    user_email.admin_order_field = 'user__email'

    def has_avatar(self, obj):
        return bool(obj.avatar)
    has_avatar.short_description = 'Аватар'
    has_avatar.boolean = True