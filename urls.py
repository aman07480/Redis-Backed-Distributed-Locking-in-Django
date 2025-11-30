from django.urls import path
from .views import WalletDebitView

urlpatterns = [
    path("wallet/debit/", WalletDebitView.as_view())
]
