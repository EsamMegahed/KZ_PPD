from django.shortcuts import render
from product.models import Product
from .forms import ReportSelectFieldsForm
import csv
from django.http import HttpResponse
# Create your views here.


def product_report(request):
    if request.method == 'POST':
        form = ReportSelectFieldsForm(request.POST)
        if form.is_valid():
            selected_products = form.cleaned_data['products']
            response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
            response['Content-Disposition'] = 'attachment; filename=Product_report.csv'

            writer = csv.writer(response)
            writer.writerow([
                'Title'.ljust(20).rjust(10),
                'Category'.ljust(20),
                'Total',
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
            ])

            for  product in selected_products:
                if hasattr(product, 'product_plan'):
                    writer.writerow([
                    product.title,
                    product.category,
                    product.plan_quantity,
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
                    ])

                else :
                    writer.writerow([
                    product.title,
                    product.category,
                    product.plan_quantity,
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
                    ])
                    
            return response
            
    else:
        form = ReportSelectFieldsForm()
    
    context = {'form':form}
    return render(request, 'test.html', context)