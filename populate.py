import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_project.settings')
django.setup()

from catalog.models import Product, Comment

def populate():
    Product.objects.all().delete()
    
    products_data = [
        {"name": "Apple iPhone 15 Pro", "description": "Ən son model iPhone, 256GB, Titanyum. Möhtəşəm kamera.", "price": 2499.00},
        {"name": "Samsung Galaxy S24 Ultra", "description": "Yeni süni intellekt xüsusiyyətlərinə malik flaqman S seriyası.", "price": 2699.00},
        {"name": "MacBook Air M3", "description": "Yüngül və güclü Apple noutbuku, 13.6 inç ekran.", "price": 2899.00},
        {"name": "Sony PlayStation 5", "description": "Yeni nəsil oyun konsolu. 8K dəstəkli.", "price": 1199.00},
        {"name": "Dyson Airwrap", "description": "Multi-styler saç şəkilləndirici. Saçlara zərər vermədən şəkilləndirmə.", "price": 1399.00},
        {"name": "AirPods Pro 2", "description": "Aktiv səs-küy ləğvi xüsusiyyətli qulaqlıq. Şəffaf rejim.", "price": 549.00},
        {"name": "Xiaomi Robot Vacuum S10", "description": "Ağıllı robot tozsoran. Güclü sorma gücü və lazer naviqasiya.", "price": 499.00},
    ]
    
    for item in products_data:
        prod = Product.objects.create(**item)
        Comment.objects.create(product=prod, user_name="Əli", text="Əla məhsuldur, tövsiyə edirəm!")
        Comment.objects.create(product=prod, user_name="Nərmin", text="Təşəkkürlər, qiymətinə dəyər.")

if __name__ == '__main__':
    populate()
    print("Məlumatlar bazaya uğurla əlavə edildi.")
