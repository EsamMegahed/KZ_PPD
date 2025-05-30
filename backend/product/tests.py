from django.test import TestCase
from faker import Faker
from PIL import Image
import random
from django.core.files.base import ContentFile
from io import BytesIO
from .models import Product, Category

fake = Faker()

class BulkCreateTest(TestCase):

    @staticmethod
    def generate_image():
        image = Image.new('RGB', (800, 600), color=(random.randint(0, 255), 
                                                random.randint(0, 255), 
                                                random.randint(0, 255)))
        image_io = BytesIO()
        image.save(image_io, format='JPEG')
        return ContentFile(image_io.getvalue(), name=f"{fake.word()}.jpg")
    
    def setUp(self):
        # Create some categories first
        for _ in range(5):  # Create 5 categories
            Category.objects.create(
                name=fake.word(),
            )

    def test_create_1000_objects(self):
        #categories = list(Category.objects.all())
        categories = list(Category.objects.all())
        for i in range(1000):
            Product.objects.create(
                title=fake.sentence(nb_words=3),
                sub_title=fake.sentence(nb_words=6),
                description=fake.text(max_nb_chars=500),
                category=random.choice(categories),
                image=self.generate_image()
            )
        
        # Verify the count
        self.assertEqual(Product.objects.count(), 1000)