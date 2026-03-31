from .views import UserViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'students', UserViewSet, basename='student')
urlpatterns = router.urls