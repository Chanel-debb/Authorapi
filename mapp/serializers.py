from rest_framework import serializers
from  .models import Author


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        # fields = [
        #     'id',
        #     'first_name',
        #     'last_name',
        #     'other_names',
        #     'email',
        #     'phone_number',
        #     'image',
        #     'about',
        #     'created_at',
        #     'updated_at'
        # ]
        fields = '__all__'
        read_only_fields = [
            'id',
            'created_at',
            'updated_at'
        ]
