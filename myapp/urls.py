"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'),
    path('index/', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('fpass/', views.fpass, name='fpass'),
    path('newpass/', views.newpass, name='newpass'),
    path('otp', views.otp, name='otp'),
    path('feedback/', views.feedback, name='feedback'),
    path('gallery/', views.gallery, name='gallery'),
    path('categories/', views.categories, name='categories'),
    path('upload/', views.upload, name='upload'),
    path('uprofile/', views.uprofile, name='uprofile'),
    path('cindex/', views.cindex, name='cindex'),
    path('cgallery/', views.cgallery, name='cgallery'),
    path('afeedback/', views.afeedback, name='afeedback'),
    path('customer-booking/', views.customer_booking, name='customer_booking'),
    path('artist-booking/', views.artist_booking, name='artist_booking'),
    path('category_posts/', views.category_posts, name='category_posts'),
    path("artist/<int:artist_id>/", views.artist_profile, name="artist_profile"),
    path("artist/category/", views.artist_category, name="artist_category"),
    path("artistcpost/<str:category>/", views.artistcpost, name="artistcpost"),
     
    
]
