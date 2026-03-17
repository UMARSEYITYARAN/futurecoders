from django.views.generic import TemplateView
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView, ListView
from app.form import ContactForm
from app.models import Mentors, Portfolio

class IndexView(TemplateView):
    template_name = 'index.html'

from django.shortcuts import render

def home(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")

        print(name, phone)

    return render(request,"index.html")
class ContactView(FormView):
    form_class = ContactForm
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

    from django.views import View
    from django.shortcuts import render

    class ContactView(View):

        def get(self, request):
            return render(request, "contact.html")

        def post(self, request):
            name = request.POST.get("name")
            course = request.POST.get("course")
            phone = request.POST.get("phone_number")

            print(name, course, phone)

            return render(request, "contact.html")




