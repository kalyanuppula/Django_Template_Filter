from django.shortcuts import render
from testapp.models import FilterModel

# Create your views here.
def filter_view(request):
    filter_model = FilterModel.objects.all()
    return render(request, 'filter.html', {'filter_model': filter_model})

