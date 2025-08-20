from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from django.contrib.auth.views import LoginView, LogoutView
from .forms import SignUpForm

class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "accounts/signup.html"
    success_url = reverse_lazy("accounts:login")

class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True  
    def get_success_url(self):
        return self.get_redirect_url() or reverse_lazy("accounts:dashboard")

class DashboardView(TemplateView):
    template_name = "accounts/dashboard.html"
