from django.contrib import admin
from django.urls import path,include
from users.views import logout_view
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/',auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/',logout_view, name='logout'),
    #path('library/', include('library.urls')), 
    path('', include('mini_games.urls')),
    path('users/', include('users.urls'))
]
