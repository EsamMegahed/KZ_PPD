from .models import Product,PlanHistory,Plan,AgricltureRecords,NestedPlan,ActiveIngredintPercentage,Category,ActiveIngredint,PackageSize
from django.contrib.auth import get_user_model
from django.views.generic import ListView,DetailView,CreateView,UpdateView,TemplateView,DeleteView,View
from django_filters.views import FilterView
from .fillters import ProductFilter
from .forms import *
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin
from django.db.models import Count, Sum, Exists, OuterRef,Case, When, Value, BooleanField
from django.urls import reverse_lazy,reverse
from django.http import HttpResponseRedirect,HttpResponse
from accounts.permissions import RoleRequiredMixin
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib import messages





User = get_user_model()

# --------- Start Home Section ---------

class HomeView(LoginRequiredMixin,TemplateView):
    template_name= "home/home_view.html"
    def get_products(self):
        products = Product.objects.all()
        products_data = {}
        products_data['total_products'] = products.aggregate(total= Count('id'))
        products_data['total_packages'] = products.aggregate(total = Sum('plan_quantity'))
        products_data['last_updated_product'] = products.order_by('-Updated_at')[:5]
        
        records_count_add = products.annotate(
            has_record=Exists(AgricltureRecords.objects.filter(product=OuterRef('pk'),active=True))
        )
        products_data['total_records'] = records_count_add.filter(has_record=True).count()
        return products_data
    
    def get_chart_plan_data(self):
        values = {}
        plan_query = Plan.objects.aggregate(
            january = Sum('january'),
            february=Sum('february'),
            march=Sum('march'),
            april=Sum('april'),
            may=Sum('may'),
            june=Sum('june'),
            july=Sum('july'),
            august=Sum('august'),
            september=Sum('september'),
            october=Sum('october'),
            november=Sum('november'),
            december=Sum('december'),
        )
        values['january'] = plan_query.get('january')
        values['february'] = plan_query.get('february')
        values['march'] = plan_query.get('march')
        values['april'] = plan_query.get('april')
        values['may'] = plan_query.get('may')
        values['june'] = plan_query.get('june')
        values['july'] = plan_query.get('july')
        values['august'] = plan_query.get('august')
        values['september'] = plan_query.get('september')
        values['october'] = plan_query.get('october')
        values['november'] = plan_query.get('november')
        values['december'] = plan_query.get('december')
        return values
   
    def get_total_users(self):
        users = User.objects.aggregate(
            total_users = Count('id'))
        return users
    
    def get_total_ingrediant(self):
        ingredint = ActiveIngredint.objects.aggregate(
            total = Count('id'))
        return ingredint
    
    def get_total_Packages(self):
        packages = PackageSize.objects.aggregate(
            total = Count('id'))
        return packages
    
    def get_total_categories(self):
        categories = Category.objects.aggregate(
            total = Count('id'))
        return categories
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['products'] = self.get_products()
        context['users'] = self.get_total_users()
        context['total_ingrediant'] = self.get_total_ingrediant()
        context['total_packages'] = self.get_total_Packages()
        context['total_categories'] = self.get_total_categories()
        context['plan_data'] = self.get_chart_plan_data()
        
        return context
# --------- End Home Section ---------

# --------- Start Product Section ---------

class ProductCreate(LoginRequiredMixin,RoleRequiredMixin,CreateView):
    model = Product
    form_class = ProductCreateForm  
    template_name = 'products/product_create.html'
    required_roles = ['admin']

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['product_create_form'] = context.pop('form')  
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:product_detail', kwargs={'pk': self.object.pk})
    
class ProductUpdate(LoginRequiredMixin,UpdateView):
    model = Product
    form_class = ProductUpdateForm  # Optional if you created a custom form
    template_name = 'products/product_update.html'  # The template used to render the form

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['product_create_form'] = context.pop('form')  
        context['product'] = Product.objects.get(id = self.object.pk)

        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:product_detail', kwargs={'pk': self.object.pk})


class ProductList(FilterView,RoleRequiredMixin,ListView):
    model = Product
    filterset_class = ProductFilter
    template_name = 'products/product_list.html'
    required_roles = ['admin']
    context_object_name = 'products'
    ordering = '-plan_quantity'

    
    def get_queryset(self):
        if len(self.request.GET) == 0:
            return self.model.objects.none()
        else:
            cache_key = 'product_list_queryset'
            queryset = cache.get(cache_key)
            if not queryset:
                queryset = super().get_queryset()
                
                # queryset = queryset.annotate(
                #     has_active_record=Exists(
                #         AgricltureRecords.objects.filter(
                #         product=OuterRef('pk'),
                #         active=True
                #     )))
                
                cache.set(cache_key, queryset, timeout=60*15)  # Cache for 15 minutes
            return queryset

    # def get_queryset(self):
    #     if len(self.request.GET) == 0:
    #         return self.model.objects.none()
            
    #     else:
    #         queryset = super().get_queryset()
    #         return queryset.defer('title', 'category','plan_quantity',)


class ProductDetail(LoginRequiredMixin,DetailView):
    model = Product
    template_name = 'products/product_detail.html'
    context_object_name = 'product'
   
    def get_plan_data(self):
        try:
            return Plan.objects.get(product=self.object)
        except Plan.DoesNotExist:
            return None
        
    def get_plan_data_history(self, request):
        if request.method == 'GET':
            form = PlanHistoryFormChoice(request.GET, product=self.object)
            if form.is_valid():
                plan = form.cleaned_data['product_plan']
                try:
                    data = {}
                    main_plan = self.get_plan_data()
                    plan_history = PlanHistory.objects.get(id=plan.id)
                    data['plan_history'] = plan_history
                    change = main_plan.quantity_sum - plan_history.quantity_sum
                    if plan_history.quantity_sum == 0:
                        data['ave_rate_precent'] = 0.0  # or whatever default value makes sense
                    else:
                        ave_rate_precent = round((change / plan_history.quantity_sum) * 100, 2)
                        data['ave_rate_precent'] = ave_rate_precent
                    return data
                except PlanHistory.DoesNotExist:
                    return None
        return None
    
    def get_active_ingredint(self):
        obj = self.get_object()
        ingredients = ActiveIngredintPercentage.objects.filter(product=obj).order_by('unit')
        total_sum  = ingredients.aggregate(total_precent = Sum('weight'))
        context = {}
        annotated_ingredients = []
        for ingredient in ingredients:
            if total_sum['total_precent']  > 0 :
                percent = round(100 * ingredient.weight / total_sum['total_precent'] , 3)
            ingredient.percent = percent
            annotated_ingredients.append(ingredient)
        context['total_sum'] = total_sum
        context['ingredients'] = annotated_ingredients
        return context
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['plan_data'] = self.get_plan_data()
        context['plan_data_history'] = self.get_plan_data_history(self.request)
        context['plan_history_form'] = PlanHistoryFormChoice(product=self.object)
        context['active_ingredints'] = self.get_active_ingredint()
        
        return context
    
# --------- End Product Section ---------

# --------- Start Plan Section ---------

# class PlanCreate(LoginRequiredMixin,CreateView):
#     model = Plan
#     form_class = PlanCreateForm  
#     template_name = 'products/plan_create.html'

#     def form_valid(self, form):
#         product_id = self.kwargs.get('pk')
#         product = Product.objects.get(id = product_id)
#         if Plan.objects.filter(product=product).exists():
#             form.add_error(None, 'This product already has a plan Please Go Back')
#             return self.form_invalid(form)
#         form.instance.product = product
#         return super().form_valid(form)

#     def get_context_data(self, **kwargs):
#         # Call the base implementation first to get the default context
#         context = super().get_context_data(**kwargs)
#         context['plan_create_form'] = context.pop('form')  
#         context['product'] = Product.objects.get(id = self.kwargs.get('pk'))
#         return context
    
#     def get_success_url(self):
#         # Dynamically generate the success URL with the product ID
#         return reverse_lazy('product:plan_detail', kwargs={'pk': self.object.pk})


class PlanDetails(LoginRequiredMixin,RoleRequiredMixin,DetailView):
    model = Plan
    template_name = 'products/plan_detail.html'
    context_object_name = 'plan'
    required_roles = ['admin']
    def get_avg_monthes(self):
        plan = self.object
        quantity = plan.quantity_sum
        if quantity != 0 :
            num_dict = {}
            num_dict['january'] = round(float(100 * plan.january / quantity),3)
            num_dict['february'] = round(float(100 * plan.february / quantity),3)
            num_dict['march'] = round(float(100 * plan.march / quantity),3)
            num_dict['april'] = round(float(100 * plan.april / quantity),3)
            num_dict['may'] = round(float(100 * plan.may / quantity),3)
            num_dict['june'] = round(float(100 * plan.june / quantity),3)
            num_dict['july'] = round(float(100 * plan.july / quantity),3)
            num_dict['august'] = round(float(100 * plan.august / quantity),3)
            num_dict['september'] = round(float(100 * plan.september / quantity),3)
            num_dict['october'] = round(float(100 * plan.october / quantity),3)
            num_dict['november'] = round(float(100 * plan.november / quantity),3)
            num_dict['december'] = round(float(100 * plan.december / quantity),3)
        else:
            num_dict = {}
        return num_dict
    

    def get_product(self):
        product = Product.objects.get(product_plan__pk=self.object.pk)
        return product
    
    def get_old_plans(self):
        plan = self.object
        old_palns = plan.product.product_plan_history.all().order_by('-year')
        return old_palns
  
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['avg_monthes'] = self.get_avg_monthes()
        context['old_palns'] = self.get_old_plans()
        context['product'] = self.get_product()
        
        return context

class NestedPlansDetails(LoginRequiredMixin,RoleRequiredMixin,TemplateView):
    template_name = 'products/nested_plan_details.html'
    context_object_name = 'nested_plans'
    required_roles = ['admin']
    def get_queryset(self):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(pk = product_id)
        return NestedPlan.objects.filter(product=product)
    
    def get_product(self):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(pk = product_id)
        return product
    
    def get_total_quantity(self):
        plans = self.get_queryset()
        total = 0
        for plan in plans:
            total += plan.quantity_sum
        return total
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['nested_plans'] = self.get_queryset()
        context['total_quantity'] = self.get_total_quantity()
        context['product'] = self.get_product()
        return context

class NestedPlanCreate(LoginRequiredMixin,CreateView):
    model = NestedPlan
    form_class = NestedPlanForm  
    template_name = 'products/nested_plan_create.html'

    def form_valid(self, form):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        form.instance.product = product
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['plan_create_form'] = context.pop('form')  
        context['product'] = Product.objects.get(id = self.kwargs.get('pk'))
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:nested_plan_detail', kwargs={'pk': self.kwargs.get('pk')})


class NestedPlanUpdate(LoginRequiredMixin,UpdateView):
    model = NestedPlan
    form_class = NestedPlanUpdateForm  # Optional if you created a custom form
    template_name = 'products/nested_plan_update.html'  # The template used to render the form

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['plan_create_form'] = context.pop('form')  
        context['product'] = Product.objects.get(id = self.object.product.pk)
        context['nested_plan_pk'] = self.object.pk

        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:nested_plan_detail', kwargs={'pk': self.object.product.pk})

class PlanHistoryCreate(LoginRequiredMixin,CreateView):
    model = PlanHistory
    form_class = PlanHistoryCreateForm  
    template_name = 'products/plan_history_create.html'  
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['plan_history_create_form'] = context.pop('form')  
        context['product'] = Product.objects.get(id = self.kwargs.get('pk'))

        return context
    
    def form_valid(self, form):

        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        form.instance.product = product
        return super().form_valid(form)
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        plan = Plan.objects.get(product=product)
        return reverse_lazy('product:plan_detail', kwargs={'pk': plan.pk})

class PlanHistoryDetail(LoginRequiredMixin,DetailView):
    model = PlanHistory
    template_name = 'products/plan_history_detail.html'  
    context_object_name = 'plan_history'
    
    def get_nested_plan_history(self):
         return self.get_object().plan_history_nested_plan.all()
    
    def get_product(self):
        return self.get_object().product
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['product'] = self.get_product()
        context['nested_plan_history'] = self.get_nested_plan_history()

        return context


class NestedPlanHistoryCreate(LoginRequiredMixin,CreateView):
    model = NestedPlanHistory
    form_class = NestedPlanHistoryForm  
    template_name = 'products/history_nested_plan_create.html'

    def form_valid(self, form):
        plan_history_pk = self.kwargs.get('pk')
        plan_history = PlanHistory.objects.get(pk = plan_history_pk)
        product = Product.objects.get(pk = plan_history.product.pk)
        form.instance.plan_history = plan_history
        form.instance.product = product
        return super().form_valid(form)
    
    def get_product(self):
        plan_history_pk = self.kwargs.get('pk')
        plan_history = PlanHistory.objects.get(pk = plan_history_pk)
        product = Product.objects.get(id = plan_history.product.pk)
        return product

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['history_nested_plan_create_form'] = context.pop('form')  
        context['product'] = self.get_product()
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:plan_history_detail', kwargs={'pk': self.kwargs.get('pk')})

 

class MainPlanCopyToHistory(LoginRequiredMixin,RoleRequiredMixin,View):
    required_roles = ['admin']
    def post(self, request, *args, **kwargs):
        product = Product.objects.get(pk=self.kwargs.get('pk'))
        plan = Plan.objects.get(product=product)
        nested_plan = NestedPlan.objects.filter(product=product)
        if plan.quantity_sum != 0 :
            plan_history =  PlanHistory.objects.create(
                year=timezone.now(),
                product=product
            )
            plan_history.save()
            for plan in nested_plan:
                NestedPlanHistory.objects.create(
                    plan_history=plan_history,
                    package_size=plan.package_size,
                    is_has_record=plan.is_has_record,
                    january=plan.january,
                    february=plan.february,
                    march=plan.march,
                    april=plan.april,
                    may=plan.may,
                    june=plan.june,
                    july=plan.july,
                    august=plan.august,
                    september=plan.september,
                    october=plan.october,
                    november=plan.november,
                    december=plan.december,

                )
            return HttpResponseRedirect(
                reverse("product:plan_detail", kwargs={'pk': self.kwargs.get('pk')})
            )
        else:
            messages.error(request, "You have to add some data to make a copy to history.")
            return HttpResponseRedirect(
                reverse("product:plan_detail", kwargs={'pk': self.kwargs.get('pk')})
            )
    
# --------- End Plan Section ---------    
    

# --------- Start Active Ingredint Section ---------   



class ActiveIngredintPercentageCreate(LoginRequiredMixin,CreateView):
    model = ActiveIngredintPercentage
    form_class = ActiveIngredintPercentageCreateForm  
    template_name = 'products/active_ingradiant_percentage_create.html'  
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['active_ingradint_form'] = context.pop('form')  
        context['product'] = self.get_product()
        context['active_ingredints'] = self.get_active_ingredint()
        return context
    
    def form_valid(self, form):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        form.instance.product = product
        return super().form_valid(form)
    
    def get_product(self):
        product = Product.objects.get(pk=self.kwargs.get('pk') )
        return product
    
    def get_active_ingredint(self):
        product_id = self.kwargs.get('pk')
        ingredients = ActiveIngredintPercentage.objects.filter(product__pk=product_id).order_by('unit')
        total_sum  = ingredients.aggregate(total_precent = Sum('weight')) 
        context = {}
        annotated_ingredients = []
        for ingredient in ingredients:
            if total_sum['total_precent']  > 0 :
                percent = round(100 * ingredient.weight / total_sum['total_precent'] , 3)
            ingredient.percent = percent
            annotated_ingredients.append(ingredient)
            
        context['total_sum'] = total_sum
        context['ingredients'] = annotated_ingredients
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        product_id = self.kwargs.get('pk')
        return reverse_lazy('product:active_ingredint_percentage_create', kwargs={'pk': product_id})


# --------- End Active Ingredint Section ---------    


# --------- Start Agriclture Records Section ---------   

class AgricltureRecordsCreate(LoginRequiredMixin,CreateView):
    model = AgricltureRecords
    form_class = AgricltureRecordsCreateForm  
    template_name = 'products/agriclture_records_create.html'  

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['agriclture_records_form'] = context.pop('form')  
        context['product'] = self.get_product() 
        context['saved_records'] = self.saved_records()
        return context

    def form_valid(self, form):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        form.instance.product = product
        return super().form_valid(form)
    
    def get_product(self):
        product = Product.objects.get(pk=self.kwargs.get('pk') )
        return product
    
    def saved_records(self):
        product_id = self.kwargs.get('pk')
        records = AgricltureRecords.objects.filter(product__pk=product_id)
        return records

    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        product_id = self.kwargs.get('pk')
        return reverse_lazy('product:agriclture_records_create', kwargs={'pk': product_id})

# --------- End Agriclture Records Section ---------   


# --------- Start Product Files Section ---------  

class ProductFileCreate(LoginRequiredMixin,CreateView):
    model = ProductFile
    form_class = ProductFileCreateForm  
    template_name = 'products/product_file_create.html'  

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['product_file_form'] = context.pop('form')  
        context['product'] = self.get_product() 
        context['saved_files'] = self.saved_files()
        return context

    def form_valid(self, form):
        product_id = self.kwargs.get('pk')
        product = Product.objects.get(id = product_id)
        form.instance.product = product
        return super().form_valid(form)
    
    def get_product(self):
        product = Product.objects.get(pk=self.kwargs.get('pk') )
        return product
    
    def saved_files(self):
        product_id = self.kwargs.get('pk')
        records = ProductFile.objects.filter(product__pk=product_id)
        return records

    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        product_id = self.kwargs.get('pk')
        return reverse_lazy('product:product_file_create', kwargs={'pk': product_id})



# --------- End Product Files Section ---------  


# --------- Start Product Manage Section ---------   

# ----- Start Category -----
class CategoryCreate(LoginRequiredMixin,CreateView):
    model = Category
    form_class = CategoryCreateForm  
    template_name = 'product_manage/category_create.html'  
    
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['category_create_form'] = context.pop('form')  
        context['categories'] = self.obj_data() 
        return context
    
    def obj_data(self):
        obj = self.model.objects.all().annotate(his_products=Count('category')).order_by('-his_products')
        return obj

    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:category_create')

# ----- End Category -----



# ----- Start Active Ingredint -----
class ActiveIngredintCreate(LoginRequiredMixin,CreateView):
    model = ActiveIngredint
    form_class = ActiveIngredintCreateForm  
    template_name = 'product_manage/active_ingredint_create.html'
    
    def obj_data(self):
        obj = self.model.objects.all().annotate(
            his_products=Count('active_ingredint__product', distinct=True)).order_by('-his_products')
        return obj

    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['active_ingredint_create_form'] = context.pop('form')  
        context['active_ingredints'] = self.obj_data() 
        return context
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:active_ingredint_create')

# ----- End Active Ingredint -----



# ----- Start Package Size -----
class PackageSizeCreate(LoginRequiredMixin,CreateView):
    model = PackageSize
    form_class = PackageSizeCreateForm  
    template_name = 'product_manage/package_size_create.html'  
    
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['package_size_create_form'] = context.pop('form')  
        context['package_sizes'] = self.obj_data()
        return context
    
    def obj_data(self):
        obj = self.model.objects.all().annotate(his_products=Count('package_size_m2m')).order_by('-his_products')
        return obj
    
    def get_success_url(self):
        # Dynamically generate the success URL with the product ID
        return reverse_lazy('product:package_size_create')

# ----- End Package Size -----


# --------- End Product Manage Section ---------   



# --------- Start Delete Section --------- 

class DeleteView(LoginRequiredMixin,RoleRequiredMixin,TemplateView):
    template_name= "delete/delete_view.html"
    required_roles = ['admin']

    def get_products(self):
        return Product.objects.all()
    
    def get_package_sizes(self):
        return PackageSize.objects.all().annotate(
            his_products=Count('package_size_m2m')).order_by('-his_products')

    
    def get_categories(self):
        return Category.objects.all().annotate(
            his_products=Count('category')).order_by('-his_products')
    
    def get_active_ingredint(self):
        return ActiveIngredint.objects.all().annotate(
            his_products=Count('active_ingredint__product', distinct=True)).order_by('-his_products')
    
    def get_context_data(self, **kwargs):
        # Call the base implementation first to get the default context
        context = super().get_context_data(**kwargs)
        context['products'] = self.get_products()
        context['package_sizes'] = self.get_package_sizes()
        context['categories'] = self.get_categories()
        context['active_ingredints'] = self.get_active_ingredint()
     
        return context


@login_required
def product_delete(request, pk):
    if request.user.role == 'admin' :
        product = Product.objects.get(pk=pk)
        product.delete()
        return HttpResponseRedirect(
            reverse("product:delete_view")
        )
    else:
        raise PermissionDenied
    
@login_required
def category_delete(request, pk):
    if request.user.role == 'admin' :
        category = Category.objects.get(pk=pk)
        category.delete()
        return HttpResponseRedirect(
            reverse("product:delete_view")
        )
    else:
        raise PermissionDenied
    
@login_required
def package_size_delete(request, pk):
    if request.user.role == 'admin' :
        package_size = PackageSize.objects.get(pk=pk)
        package_size.delete()
        return HttpResponseRedirect(
            reverse("product:delete_view")
        )
    else:
        raise PermissionDenied
    
@login_required
def active_ingredint_delete(request, pk):
    if request.user.role == 'admin' :
        active_ingredint = ActiveIngredint.objects.get(pk=pk)
        active_ingredint.delete()
        return HttpResponseRedirect(
            reverse("product:delete_view")
        )
    else:
        raise PermissionDenied
    
@login_required
def active_ingredint_percentage_delete(request, pk):
    if request.user.role == 'admin' :
        active_ingredint_percentage = ActiveIngredintPercentage.objects.get(pk=pk)
        product_pk = active_ingredint_percentage.product.pk
        active_ingredint_percentage.delete()
        return HttpResponseRedirect(
            reverse("product:active_ingredint_percentage_create", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied
    
@login_required
def agriclture_record_delete(request, pk):
    if request.user.role == 'admin' :
        agriclture_record = AgricltureRecords.objects.get(pk=pk)
        product_pk = agriclture_record.product.pk
        agriclture_record.delete()
        return HttpResponseRedirect(
            reverse("product:agriclture_records_create", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied
    
@login_required
def product_file_delete(request, pk):
    if request.user.role == 'admin' :
        product_file = ProductFile.objects.get(pk=pk)
        product_pk = product_file.product.pk
        product_file.delete()
        return HttpResponseRedirect(
            reverse("product:product_file_create", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied
    

@login_required
def nested_plan_delete(request, pk):
    if request.user.role == 'admin' :
        nested_plan = NestedPlan.objects.get(pk=pk)
        product_pk = nested_plan.product.pk
        nested_plan.delete()
        return HttpResponseRedirect(
            reverse("product:nested_plan_detail", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied


@login_required
def plan_history_delete(request, pk):
    if request.user.role == 'admin' :
        plan_history = PlanHistory.objects.get(pk=pk)
        product_pk = plan_history.product.pk
        plan_history.delete()
        return HttpResponseRedirect(
            reverse("product:plan_detail", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied
    

@login_required
def nested_plan_history_delete(request, pk):
    if request.user.role == 'admin' :
        nested_plan_istory = NestedPlanHistory.objects.get(pk=pk)
        product_pk = nested_plan_istory.plan_history.pk
        nested_plan_istory.delete()
        return HttpResponseRedirect(
            reverse("product:plan_history_detail", kwargs={'pk': product_pk})
        )
    else:
        raise PermissionDenied


# --------- End Delete Section ---------   



