from django.shortcuts import render
from product.models import Product,Plan
from .forms import GeneralPlanReportForm,NestedPlanReportForm
import csv
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.views.generic import TemplateView
from django.core.exceptions import PermissionDenied

# Create your views here.


@login_required
def general_plan_report(request):
    if request.user.role == 'admin':
        if request.method == 'POST':
            form = GeneralPlanReportForm(request.POST)
            if form.is_valid():

                selected_monthes = form.cleaned_data['months']
                selected_products = form.cleaned_data['products']
                response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
                response['Content-Disposition'] = 'attachment; filename=Product_report.csv'

                writer = csv.writer(response)

                header = [filed for filed in selected_monthes]
                header.insert(0,'Product')
                header.insert(1,'Category')
                header.insert(len(header),'Total Selected')
                header.insert(len(header),'Total Plan Quantity')

                writer.writerow(header)

                for product in selected_products:
                    row = []
                    total = 0
                    try:
                        plan = product.product_plan
                    except Plan.DoesNotExist:
                        
                        class DummyPlan:
                            january = 0
                            february = 0
                            march = 0
                            april = 0
                            may = 0
                            june = 0
                            july = 0
                            august = 0
                            september = 0
                            october = 0
                            november = 0
                            december = 0
                            quantity_sum = 0
                        plan = DummyPlan()

                    for mothe in selected_monthes:
                        value = getattr(plan,mothe)
                        row.append(value)
                        total += value

                    row.insert(0,product.title)
                    row.insert(1,product.category)
                    row.insert(len(row),total)
                    row.insert(len(row),plan.quantity_sum)
                
                    writer.writerow(row)
                        
                return response
                
        else:
            form = GeneralPlanReportForm()
        
        context = {'form':form}
        return render(request, 'general.html', context)
    else:
        raise PermissionDenied

@login_required
def nested_plan_report(request):
    if request.method == 'POST':
        form = NestedPlanReportForm(request.POST)
        if form.is_valid():
            selected_monthes = form.cleaned_data['months']
            selected_products = form.cleaned_data['products']
            products_with_relations = selected_products.select_related('product').iterator()
            response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
            response['Content-Disposition'] = 'attachment; filename=Product_package_report.csv'

            writer = csv.writer(response)

            row = [filed for filed in selected_monthes]

            row.insert(0,'Product')
            row.insert(1,'Package Size')
            row.insert(len(row),'Total Selected')
            row.insert(len(row),'Package Quantity')

            writer.writerow(row)

            for product in products_with_relations:
                row = []
                total = 0
                
                for mothe in selected_monthes:
                    value = getattr(product,mothe)
                    row.append(value)
                    total += value

                row.insert(0,product.product.title)
                row.insert(1,product.package_size)
                row.insert(len(row),total)
                row.insert(len(row),product.quantity_sum)
             
                writer.writerow(row)

            return response
            
    else:
        form = NestedPlanReportForm()
    
    context = {'form':form}
    return render(request, 'nested_plan_report.html', context)