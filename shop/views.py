from django.shortcuts import render,get_list_or_404
from django.views.generic.base import TemplateView
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q
from django.db.models import Count
from .models import Product,Contact,Category
from .forms import ContactForm

class HomeTemplateView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['context'] = Product.objects.filter(price__gte=45000000)
        return context

def normalize_query(q):
    if not q:
        return ''
    q = q.strip()
    q = " ".join(q.split())

    return q


class SearchView(ListView):
    template_name = 'search_result.html'
    context_object_name = 'products'

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        query = normalize_query(query)

        if not query:
            return Product.objects.none()
        
        qs = Product.objects.all()
        exact = qs.filter(name__iexact=query)
        if exact.exists():
            return exact
        
        starts = qs.filter(name__istartswith=query)
        if starts.exists():
            return starts
        
        contains = qs.filter(name__icontains=query)
        if contains.exists():
            return contains
        
        fuzzy = qs.annotate(similarity=TrigramSimilarity('name',query)).filter(similarity__gt=0.1).order_by('-similarity')
        if fuzzy.exists():
            return fuzzy
        
        return Product.objects.none()
    

class CategoryTemplateView(TemplateView):
    template_name = 'categories.html'
    categories = Category.objects.annotate(product_count=Count('categories'))
    for cat in categories:
        cat.first_product = Product.objects.filter(category=cat).first()
    extra_context = {'categories':categories}


class ProductsTemplateView(ListView):
    template_name = 'products.html'
    model = Product
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.all()
    


class DiscountsTemplateView(ListView):
    template_name = 'discounts.html'
    model = Product
    context_object_name = 'products'

    def get_queryset(self):
        return Product.objects.all()
    


class CategoryProductsView(ListView):
    model = Product
    template_name = 'category_products.html'
    context_object_name = 'products'

    def get_queryset(self):
        category = Category.objects.get(id=self.kwargs['id'])
        return Product.objects.filter(category=category,available=True)
    

class ContactUsTemplateView(LoginRequiredMixin,CreateView):
    model = Contact
    form_class = ContactForm
    template_name = 'contactus.html'
    success_url = reverse_lazy('shop:home')
     
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
    
