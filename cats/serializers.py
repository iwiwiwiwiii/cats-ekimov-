from rest_framework import serializers
from .models import Cat, Owner

class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = ('id', 'first_name', 'last_name', 'cats') 


class CatSerializer(serializers.ModelSerializer):
    owner = OwnerSerializer(read_only=True) 
    
    class Meta:
        model = Cat
        fields = ('id', 'name', 'color', 'birth_year', 'owner')