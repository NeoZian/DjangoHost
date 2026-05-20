from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import SalesData
class SalesDataListView(ListView):
    model = SalesData
    template_name = 'sales/data_list.html'
    context_object_name = 'sales_data'
class SalesDataCreateView(CreateView):
    model = SalesData
    fields = ['region', 'revenue']
    template_name = 'sales/data_form.html'
class SalesDataUpdateView(UpdateView):
    model = SalesData
    fields = ['region', 'revenue']
    template_name = 'sales/data_form.html'
class SalesDataDeleteView(DeleteView):
    model = SalesData
    template_name = 'sales/data_confirm_delete.html'
    success_url = reverse_lazy('data-list')
