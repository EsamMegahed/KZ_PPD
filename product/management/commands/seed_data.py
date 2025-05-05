from django.core.management.base import BaseCommand
from django.test import TestCase
from faker import Faker
from PIL import Image
import random
from django.core.files.base import ContentFile
from io import BytesIO
from product.models import Product, Category,Plan,NestedPlan

fake = Faker()

class Command(BaseCommand):
    help = 'Seeds the database with test data'

    def handle(self, *args, **options):
        self.stdout.write("Seeding data...")
        
        # Create categories if they don't exist
        if Category.objects.count() < 5:
            for _ in range(5):
                Category.objects.create(
                    name=fake.word(),
                )
        
        categories = list(Category.objects.all())
        
        # Create 1000 products
        for i in range(1000):
            Product.objects.create(
                title=fake.sentence(nb_words=3),
                sub_title=fake.sentence(nb_words=6),
                description=fake.text(max_nb_chars=500),
                category=random.choice(categories),
                image=self.generate_image()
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