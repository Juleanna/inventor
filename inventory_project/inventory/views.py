from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Equipment
from .serializers import EquipmentSerializer
from .filters import EquipmentFilter  # если ты используешь кастомный фильтр

from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.serializers import Serializer, CharField

class EquipmentViewSet(ModelViewSet):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = EquipmentFilter  # можно заменить на filterset_fields, если без кастомизации
    search_fields = ['name', 'serial_number', 'location']
    ordering_fields = ['name', 'purchase_date', 'last_maintenance_date']
    ordering = ['name']


# Сериализатор для регистрации пользователя
class RegisterSerializer(Serializer):
    username = CharField(max_length=100)
    password = CharField(max_length=100)

# Регистрация нового пользователя
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register(request):
    if request.method == 'POST':
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            user = User.objects.create_user(username=username, password=password)
            return Response({"message": "Пользователь создан"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Логин пользователя и получение JWT токена
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login(request):
    from rest_framework_simplejwt.tokens import RefreshToken

    if request.method == 'POST':
        username = request.data.get('username')
        password = request.data.get('password')
        user = User.objects.filter(username=username).first()

        if user and user.check_password(password):
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            })
        return Response({"message": "Неверное имя пользователя или пароль"}, status=status.HTTP_400_BAD_REQUEST)
