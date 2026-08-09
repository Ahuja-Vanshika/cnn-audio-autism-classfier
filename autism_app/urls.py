from django.urls import path
from django.conf import settings
from . import views
from django.conf.urls.static import static
from .views import logout_view


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('signup/', views.signup, name='signup'),
    path('profile/', views.profile, name='profile'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('home2/', views.home2, name='home2'),
    path('about2/', views.about2, name='about2'),
    path('submit-mchat/', views.submit_mchat, name='submit_mchat'),
    path('submit-aq/', views.submit_aq, name='submit_aq'),
    path('submit-assq/', views.submit_assq, name='submit_assq'),
    path('logout/', logout_view, name='logout'),
    path('upload-video/', views.upload_video, name='upload_video'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

