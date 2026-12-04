from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views, web_views

router = DefaultRouter()
router.register("schools", views.SchoolViewSet, basename="api-school")

urlpatterns = [
    path("api/", include(router.urls)),
    path("schools/", web_views.SchoolListView.as_view(), name="school-list"),
    path("schools/add/", web_views.SchoolCreateView.as_view(), name="school-create"),
    path("schools/<int:pk>/", web_views.SchoolDetailView.as_view(), name="school-detail"),
    path("schools/<int:pk>/edit/", web_views.SchoolUpdateView.as_view(), name="school-update"),
    path("schools/<int:pk>/delete/", web_views.SchoolDeleteView.as_view(), name="school-delete"),
]