from django.shortcuts import render
from product.models import Product
from .forms import GeneralPlanReportForm,NestedPlanReportForm
import csv
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
# Create your views here.

@login_required
def general_plan_report(request):
    if request.method == 'POST':
        form = GeneralPlanReportForm(request.POST)
        if form.is_valid():
            selected_products = form.cleaned_data['products']
            response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
            response['Content-Disposition'] = 'attachment; filename=Product_report.csv'

            writer = csv.writer(response)
            writer.writerow([
                'Title'.ljust(20).rjust(10),
                'Category'.ljust(20),
                'january',
                'february',
                'march',
                'april',
                'may',
                'june',
                'july',
                'august',
                'september',
                'october',
                'november',
                'december',
                'Total',
            ])

            for  product in selected_products:
                if hasattr(product, 'product_plan'):
                    writer.writerow([
                    product.title,
                    product.category,
                    product.product_plan.january,
                    product.product_plan.february,
                    product.product_plan.march,
                    product.product_plan.april,
                    product.product_plan.may,
                    product.product_plan.june,
                    product.product_plan.july,
                    product.product_plan.august,
                    product.product_plan.september,
                    product.product_plan.october,
                    product.product_plan.november,
                    product.product_plan.december,
                    product.plan_quantity,
                    ])

                else :
                    writer.writerow([
                    product.title,
                    product.category,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    product.plan_quantity,
                    ])
                    
            return response
            
    else:
        form = GeneralPlanReportForm()
    
    context = {'form':form}
    return render(request, 'general.html', context)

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

            row.insert(0,'Product'.ljust(20))
            row.insert(1,'Package Size')
            row.insert(len(row),'Quantity')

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
             
                writer.writerow(row)

            return response
            
    else:
        form = NestedPlanReportForm()
    
    context = {'form':form}
    return render(request, 'nested_plan_report.html', context)