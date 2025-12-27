from django.db import models


class Voice(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField('音色名称', max_length=100)
    voice_type = models.CharField('voice_type', max_length=100, unique=True)
    is_active = models.BooleanField('是否启用', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        db_table = 'voice'
        verbose_name = '音色'
        verbose_name_plural = '音色管理'

    def __str__(self):
        return f'{self.name} ({self.voice_type})'
