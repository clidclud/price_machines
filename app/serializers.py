from rest_framework import serializers
from .models import General, Machine, CNCSystem, Option

class GeneralSerializer(serializers.ModelSerializer):
    class Meta:
        model = General
        fields = '__all__'

class MachineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Machine
        fields = '__all__'
        read_only_fields = ['price']

class CNCSystemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CNCSystem
        fields = '__all__'
        read_only_fields = ['price']

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = '__all__'
        read_only_fields = ['price']

class MachineWithChildrenSerializer(serializers.ModelSerializer):
    cnc_systems = CNCSystemSerializer(many=True, read_only=True)
    options = OptionSerializer(many=True, read_only=True)
    
    class Meta:
        model = Machine
        fields = '__all__'
        read_only_fields = ['price']