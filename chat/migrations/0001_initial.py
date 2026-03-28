# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.db import migrations, models
from django.conf import settings


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Message',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('created_at', models.DateTimeField(verbose_name='Creation date', auto_now_add=True)),
                ('message', models.TextField(verbose_name='Message')),
            ],
            options={
                'verbose_name': 'Message',
                'verbose_name_plural': 'Messages',
            },
        ),
        migrations.CreateModel(
            name='MessageDelivery',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('delivered_at', models.DateTimeField(verbose_name='Message delivery date', blank=True, null=True)),
                ('message', models.ForeignKey(verbose_name='Message', related_name='deliveries', on_delete=models.CASCADE, to='chat.Message')),
                ('receiver', models.ForeignKey(verbose_name='Message receiver', on_delete=models.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'Message delivery',
                'verbose_name_plural': 'Messages delivery',
            },
        ),
        migrations.CreateModel(
            name='Room',
            fields=[
                ('id', models.AutoField(verbose_name='ID', primary_key=True, serialize=False, auto_created=True)),
                ('created_at', models.DateTimeField(verbose_name='Creation date', auto_now_add=True)),
                ('name', models.CharField(verbose_name='Room name', max_length=255, db_index=True)),
                ('created_by', models.ForeignKey(verbose_name='Created by', blank=True, null=True, db_column='created_by', related_name='chat_room_created', on_delete=models.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('users', models.ManyToManyField(verbose_name='Room users', related_name='chat_rooms', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'verbose_name': 'Room',
                'verbose_name_plural': 'Rooms',
            },
        ),
        migrations.AddField(
            model_name='message',
            name='room',
            field=models.ForeignKey(verbose_name='Room', related_name='messages', on_delete=models.CASCADE, to='chat.Room'),
        ),
        migrations.AddField(
            model_name='message',
            name='sender',
            field=models.ForeignKey(verbose_name='Message author', on_delete=models.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
    ]
