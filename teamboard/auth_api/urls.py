from django.urls import path
from .views import RegisterView, LoginView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
]

# KB query endpoint lives under /api/auth/ namespace per the spec
from knowledge_base.views import KBQueryView
urlpatterns += [
    path('kb/query/', KBQueryView.as_view(), name='kb-query'),
]
