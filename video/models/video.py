from django.db import models
from .account import Account
from .voice import Voice


class Video(models.Model):
    STATUS_CHOICES = [
        (0, '未生成'),
        (1, '已合成语音'),
        (2, '已生成图片'),
        (3, '已生成视频'),
        (9, '生成失败'),
    ]

    account = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        db_column='account_id',
        verbose_name='所属账号'
    )

    id = models.BigAutoField(primary_key=True)
    title = models.CharField('视频名称', max_length=200)
    script = models.TextField('文案内容')

    video_path = models.CharField('视频文件路径', max_length=500, blank=True, null=True)
    subtitle_path = models.CharField('字幕文件路径', max_length=500, blank=True, null=True)
    audio_path = models.CharField('语音文件路径', max_length=500, blank=True, null=True)

    status = models.SmallIntegerField(
        '视频状态',
        choices=STATUS_CHOICES,
        default=0
    )

    is_published = models.BooleanField('是否发布', default=False)

    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    voice = models.ForeignKey(
        Voice,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name='视频音色'
    )

    class Meta:
        db_table = 'video'   # 👈 对应你手动建的 MySQL 表
        verbose_name = '视频'
        verbose_name_plural = '视频管理'
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['account']),
        ]

    def __str__(self):
        return self.title
