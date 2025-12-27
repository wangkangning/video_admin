from django.db import models


class SpeechTask(models.Model):
    class Status(models.TextChoices):
        CREATED = 'created', '已创建'
        SUBMITTED = 'submitted', '已提交'
        PROCESSING = 'processing', '合成中'
        SUCCESS = 'success', '成功'
        FAILED = 'failed', '失败'

    id = models.BigAutoField(primary_key=True)

    video = models.ForeignKey(
        'Video',
        related_name='speech_tasks',
        on_delete=models.CASCADE,
        verbose_name='所属视频'
    )

    voice = models.ForeignKey(
        'Voice',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name='使用音色'
    )

    task_id = models.CharField(
        max_length=64,
        unique=True,
        db_index=True,
        verbose_name='火山任务ID'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CREATED,
        verbose_name='任务状态'
    )

    status_log = models.TextField(
        blank=True,
        verbose_name='状态日志 / 错误信息'
    )

    audio_url = models.URLField(
        blank=True,
        verbose_name='音频下载URL'
    )

    audio_file = models.FileField(
        upload_to='audio/',
        blank=True,
        verbose_name='本地音频文件'
    )

    subtitle_json = models.JSONField(
        null=True,
        blank=True,
        verbose_name='字幕与时间轴数据'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='创建时间'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='更新时间'
    )

    class Meta:
        db_table = 'speech_task'
        verbose_name = '语音合成任务'
        verbose_name_plural = '语音合成任务'

    def __str__(self):
        return f'{self.video_id} - {self.task_id} - {self.status}'
