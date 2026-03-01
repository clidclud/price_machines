from rest_framework import viewsets
from .models import General, Machine, CNCSystem, Option
from .serializers import (
    GeneralSerializer, 
    MachineSerializer, 
    CNCSystemSerializer, 
    OptionSerializer,
    MachineWithChildrenSerializer
)

class GeneralViewSet(viewsets.ModelViewSet):
    queryset = General.objects.all()
    serializer_class = GeneralSerializer

class MachineViewSet(viewsets.ModelViewSet):
    queryset = Machine.objects.all()
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return MachineWithChildrenSerializer
        return MachineSerializer

class CNCSystemViewSet(viewsets.ModelViewSet):
    queryset = CNCSystem.objects.all()
    serializer_class = CNCSystemSerializer
    
    def get_queryset(self):
        queryset = CNCSystem.objects.all()
        machine_id = self.request.query_params.get('machine')
        if machine_id:
            queryset = queryset.filter(machine_id=machine_id)
        return queryset

class OptionViewSet(viewsets.ModelViewSet):
    queryset = Option.objects.all()
    serializer_class = OptionSerializer
    
    def get_queryset(self):
        queryset = Option.objects.all()
        machine_id = self.request.query_params.get('machine')
        if machine_id:
            queryset = queryset.filter(machine_id=machine_id)
        return queryset
