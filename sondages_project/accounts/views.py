from django.views.generic import TemplateView
from django.shortcuts import render, redirect
from .forms import RegisterForm

class RegisterView(TemplateView):
    template_name = 'registration/register.html'

    def get(self, request):
        return render(request, self.template_name, {'form': RegisterForm()})

    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        return render(request, self.template_name, {'form': form})
