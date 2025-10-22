from rest_framework import serializers
from . import models
from django.db import models as dj_models

serializers_dict = {}

for model_name in dir(models):
    model = getattr(models, model_name)
    try:
        if isinstance(model, type) and issubclass(model, dj_models.Model):
            serializer_class = type(
                f"{model_name}Serializer",
                (serializers.ModelSerializer,),
                {
                    'Meta': type('Meta', (), {'model': model, 'fields': '__all__'})
                }
            )
            serializers_dict[model_name] = serializer_class
    except TypeError:
        pass
