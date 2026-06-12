from django.urls import path
from .views import KBSummaryView, KBQueryView

urlpatterns = [
    path('kb-summary/', KBSummaryView.as_view(), name='kb-summary'),
]
