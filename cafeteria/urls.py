from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

# Inicializamos el enrutador automático
router = DefaultRouter()

# Registramos todas las rutas de la API
router.register(r'cafeteria', CafeteriaViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'roles', RolViewSet)
router.register(r'usuarios', UsuarioViewSet)
router.register(r'pedido', PedidoViewSet)
router.register(r'producto', ProductoViewSet)
router.register(r'detallepedido', DetallePedidoViewSet)
router.register(r'pagos', PagoViewSet)

# Definimos los urlpatterns incluyendo las rutas generadas por el router
urlpatterns = [
    path('cafeteria/', include(router.urls)),
]