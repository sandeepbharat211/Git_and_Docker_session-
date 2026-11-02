from rest_framework.routers import DefaultRouter

from .views import ChildProfileViewSet

router = DefaultRouter()
router.register("", ChildProfileViewSet, basename="child")
urlpatterns = router.urls