from django.http import HttpResponseNotFound
from django.shortcuts import render, redirect
from .models import Services
from django.views.generic.edit import  CreateView, DeleteView
from .forms import ServicesForm

# Create your views here.
def index(request):
    text_name = 'GLory'
    context = {'text_name':text_name}
    return render(request, 'web_glory/index.html', context)

class ServicesCreateView(CreateView):
        template_name = 'web_glory/my_form.html'
        form_class = ServicesForm
        success_url = '/web_glory/'


def my_record(request):
    people_kol = Services.objects.count()
    context = {'people_kol': people_kol}
    return render(request, 'web_glory/my_record.html', context)

def record(request):
         server = Services.objects.order_by()
         context = {'server':server}
         return render(request, 'web_glory/record.html', context)



def cost(request):
    text_cost = "Здесь вы можите ознакомится со стоимостью на процедуры"
    context = {'text': text_cost}
    return render(request, 'web_glory/cost.html', context)

def job(request):
    return render(request, 'web_glory/job.html')



def edit_form(request, id):
    server = Services.objects.get(id=id)
    if request.method =='POST':
        server.name = request.POST.get('name')
        server.day_and_data = request.POST.get('day_and_data')
        server.time = request.POST.get('time')
        server.procedure = request.POST.get('procedure')
        server.phone = request.POST.get('phone')
        server.save()
        return redirect('my_form')
    data = {'server':server}
    return render(request,'web_glory/edit_form', context=data)

class ServicesDeleteView(DeleteView):
    template_name = 'web_glory/delete.html'
    form_class = ServicesForm
    success_url = '/web_glory/'