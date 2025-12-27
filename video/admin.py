from django.contrib import admin
from .models import Account, Video, Voice


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ('id', 'account_name', 'platform', 'created_at', 'default_voice_display')
    list_filter = ('platform',)
    search_fields = ('account_name',)
    ordering = ('-created_at',)

    # 可选：防止误删
    actions = None

    def default_voice_display(self, obj):
        if obj.default_voice:
            return f'{obj.default_voice.name} ({obj.default_voice.voice_type})'
        return '-'

    default_voice_display.short_description = '默认音色'

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'account',
        'status',
        'is_published',
        'created_at',
    )

    list_filter = ('status', 'is_published', 'account__platform')
    search_fields = ('title', 'script')
    ordering = ('-created_at',)

    autocomplete_fields = ('account',)

    readonly_fields = ('created_at', 'updated_at')

@admin.register(Voice)
class VoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'voice_type', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'voice_type')