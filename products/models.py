from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته بندی")
    slug =models.SlugField(unique=True, verbose_name="نامک")
    def __str__(self):
        return self.name
class Brand(models.Model):
            name = models.CharField(max_length=100, verbose_name="نام برند")
      def __str__(self):
                return self.name
class Product(models.Model):
                    name = models.CharField(max_length=255, verbose_name="نام محصول")
                    slug = models.SlugField(unique=true, verbose_name="URLنامک برای")
                    short_description = models.CharField(max_length=500, verbose_name="خلاصه توضیحات")
                    description = models.TextField(verbose_name="توضیحات کامل")

                    meta_title = models.CharField(max_length=200, blank=True, null=True, verbose_name="عنوان سئو")
                    meta_description = models.TextField(blank=True, null=True, verbose_name="توضیحات سئو")
                    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="قیمت پایه(تومان)")
                    discount_price = models.DecimalField(max_digits=12, desimal_places=0, blank=True, null=True, verbose_name="قیمت با تخفیف")

                    image = models.ImageField(upload_to='products/', verbose_name="تصویر اصلی")
                    category = models.Foreignkey(Category, on_delete=models.SET_NULL, null=True, verbose_name="دسته بندی")
                    brand = models.Foreignkey(Brand, on _delete=models.SET_NULL, null=True, blank=True, verbose_name="برند")

                    is_active = models.BooleanField(default=True, verbose_name="فعال")
                    created_at = models.DatetimeField(auto_now_add=True, verbose_name"تاریخ ایجاد")

                    def __str_-(self):
                        return self.name
class Productvariant(models.Model):
                            Product =models.Foreignkey(Product, on_delete=models.CASCADE, related_name='variants')
                            name =_name = models.CharField(max_length=100, verbose_name="نام ویژگی(مثلا قرمز/100 میل)")
                            stock = models.PositiveIntegerField(default=0, verbose_name="موجودی انبار")
                            price_extra = models.DecimalField(max_digits=12, desimal_places=0, default=0, verbose_name="افزایش قیمت")

                            def __str__(self):
                                return f"{self.product.name} - {self.variant_name}"