from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import *
#app_name = 'sondages'
urlpatterns = [
    path('', TousLesSondagesView.as_view(), name='sondage_list'),
    path('mes-sondages/', MesSondagesView.as_view(), name='mes_sondages'),
    path('ajouter/', SondageCreateView.as_view(), name='sondage_create'),
    path('modifier/<int:pk>/', SondageUpdateView.as_view(), name='sondage_update'),
    path('supprimer/<int:pk>/', SondageDeleteView.as_view(), name='sondage_delete'),
    path('vote/<int:pk>/', VoteView.as_view(), name='sondage_vote'),
    path('resultat/<int:pk>/', ResultView.as_view(), name='sondage_result'),
    path('deconnexion/', LogoutView.as_view(next_page='sondage_list'), name='logout'),

]
