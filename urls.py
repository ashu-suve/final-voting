from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-candidate/', views.add_candidate, name='add_candidate'),
    path('add-voter/', views.add_voter, name='add_voter'),
    path('vote/', views.vote_page, name='vote_page'),
    path('cast/<int:cid>/<str:voter_roll>/', views.cast_vote, name='cast_vote'),
    path('results/', views.results, name='results'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),
]
