from django.core.management.base import BaseCommand
from product.models import ActiveIngredint
from django.contrib.staticfiles.finders import find
import csv
import os
from django.conf import settings



class Command(BaseCommand):
    help = 'Imports data from CSV file in static directory'

    def add_arguments(self, parser):
        parser.add_argument('active_ingradint', type=str, help='Path relative to static directory')

    def handle(self, *args, **kwargs):
        relative_path = kwargs['active_ingradint']
        absolute_path = find(relative_path)
        
        if not absolute_path:
            self.stderr.write(self.style.ERROR(f"File {relative_path} not found in static directories"))
            return
        
        with open(absolute_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                ActiveIngredint.objects.create(
                    active_ingredint_name=row['active ingrediant'],
                    # ... map all your fields
                )
        
        self.stdout.write(self.style.SUCCESS(f'Successfully imported data from {absolute_path}'))

# class Command(BaseCommand):
#     help = 'Import data from CSV file in static folder'

#     def add_arguments(self, parser):
#         parser.add_argument(
#             '--filename', 
#             type=str,
#             default='dashboard/CSV_files/active_ingradiant/active_ingradint.csv',
#             help='Name of the CSV file in static folder'
#         )
#         parser.add_argument(
#             '--encoding',
#             default='utf-8',
#             help='File encoding (try latin-1 if utf-8 fails)'
#         )

#     def handle(self, *args, **options):
#         filename = options['filename']
#         encoding = options['encoding']

#         static_dir = settings.STATICFILES_DIRS[0] if settings.STATICFILES_DIRS else settings.STATIC_ROOT
#         file_path = os.path.join(static_dir, filename)

#         self.stdout.write(self.style.SUCCESS(f'Starting import from {file_path}'))

#         try:
#             with open(file_path, 'r', encoding=encoding) as csvfile:
#                 reader = csv.DictReader(csvfile)
#                 for row in reader:
             
#                     ActiveIngredint.objects.create(
#                         active_ingredint_name=row['active ingrediant'],
#                         # Add more fields as needed
#                     )
#                     self.stdout.write(f'Imported: {row}')

#             self.stdout.write(self.style.SUCCESS('Successfully imported data'))

#         except FileNotFoundError:
#             self.stdout.write(self.style.ERROR(f'File not found: {file_path}'))
#         except Exception as e:
#             self.stdout.write(self.style.ERROR(f'Error: {str(e)}'))