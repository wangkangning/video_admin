from django.db import models
from .voice import Voice

class Account(models.Model):
    PLATFORM_CHOICES = [
        ('douyin', '抖音'),
        ('bilibili', 'B站'),
        ('wechat', '视频号'),
        ('xhs', '小红书'),
        ('youtube', 'YouTube'),
        ('other', '其他'),
    ]

    account_name = models.CharField('账号名称', max_length=100)
    platform = models.CharField('平台', max_length=50, choices=PLATFORM_CHOICES)

    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    default_voice = models.ForeignKey(
        'video.Voice',
        verbose_name='默认音色',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='accounts'
    )


    class Meta:
        db_table = 'account'
        unique_together = ('account_name', 'platform')
        verbose_name = '账号'
        verbose_name_plural = '账号管理'

    def __str__(self):
        return f'{self.account_name} ({self.platform})'
