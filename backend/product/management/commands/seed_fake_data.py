from django.core.management.base import BaseCommand
from django.test import TestCase
from faker import Faker
from PIL import Image
import random
from django.core.files.base import ContentFile
from io import BytesIO
from product.models import Product, Category,Plan,NestedPlan,PackageSize,PlanHistory,ActiveIngredintPercentage,ActiveIngredint

fake = Faker()

class Command(BaseCommand):
    help = 'Seeds the database with test data'

    def handle(self, *args, **options):
        self.stdout.write("Seeding data...")
        
        categories = list(Category.objects.all())
        packages = list(PackageSize.objects.all())
        active_ingredint = list(ActiveIngredint.objects.all())
        
        # Create 1000 products
        for i in range(1000):
            product = Product.objects.create(
                title=fake.sentence(nb_words=3),
                sub_title=fake.sentence(nb_words=6),
                description=fake.text(max_nb_chars=500),
                category=random.choice(categories),
                image=self.generate_image()
            )
            plan = Plan.objects.create(
                description=fake.text(max_nb_chars=500),
                product=product
            )
            for _ in range(5):
                nested_plan = NestedPlan.objects.create(
                    product=product,
                    package_size=random.choice(packages),
                    is_has_record= fake.boolean(chance_of_getting_true=50),
                    january=fake.random_int(min=0, max=50000),
                    february=fake.random_int(min=0, max=50000),
                    march=fake.random_int(min=0, max=50000),
                    april=fake.random_int(min=0, max=50000),
                    may=fake.random_int(min=0, max=50000),
                    june=fake.random_int(min=0, max=50000),
                    july=fake.random_int(min=0, max=50000),
                    august=fake.random_int(min=0, max=50000),
                    september=fake.random_int(min=0, max=50000),
                    october=fake.random_int(min=0, max=50000),
                    november=fake.random_int(min=0, max=50000),
                    december=fake.random_int(min=0, max=50000),
                )
                plan_history = PlanHistory.objects.create(
                    product=product,
                    year=fake.date_between(start_date='-5y', end_date='today'),
                    january=fake.random_int(min=0, max=50000),
                    february=fake.random_int(min=0, max=50000),
                    march=fake.random_int(min=0, max=50000),
                    april=fake.random_int(min=0, max=50000),
                    may=fake.random_int(min=0, max=50000),
                    june=fake.random_int(min=0, max=50000),
                    july=fake.random_int(min=0, max=50000),
                    august=fake.random_int(min=0, max=50000),
                    september=fake.random_int(min=0, max=50000),
                    october=fake.random_int(min=0, max=50000),
                    november=fake.random_int(min=0, max=50000),
                    december=fake.random_int(min=0, max=50000),
                )
                active_ingredints = ActiveIngredintPercentage.objects.create(
                    active_ingredint=random.choice(active_ingredint),
                    product=product,
                    weight=fake.random_int(min=0, max=1000),
                    unit='g'
                    )
                    
                
            
          
        
        self.stdout.write(self.style.SUCCESS(f"Successfully created {Product.objects.count()} products"))

    @staticmethod
    def generate_image():
        image = Image.new('RGB', (800, 600), color=(random.randint(0, 255), 
                                                random.randint(0, 255), 
                                                random.randint(0, 255)))
        image_io = BytesIO()
        image.save(image_io, format='JPEG')
        return ContentFile(image_io.getvalue(), name=f"{fake.word()}.jpg")