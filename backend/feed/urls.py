from django.urls import path
from .views import like_object

urlpatterns = [
    path("like/", like_object),
]
urlpatterns = [
    path("leaderboard/", leaderboard),
]
urlpatterns = [
    path("feed/", post_feed),
]