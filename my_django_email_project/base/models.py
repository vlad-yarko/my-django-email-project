from   django.db   import   models
from django.contrib.auth.models import User


class   Product ( models . Model ):
    name   =   models . CharField ( max_length = 150 ) # Назва продукту 
    description   =   models . TextField ( blank = True ) # Детальний опис 
    price   =   models . DecimalField ( max_digits = 10 ,   decimal_places = 2 ) # Ціна 
    image   =   models . ImageField ( upload_to = ' products/%Y/%m/%d ' ,   blank = True ) # Зображення 
    is_available   =   models . BooleanField ( default = True ) # Чи доступний товар
    created_at   =   models . DateTimeField ( auto_now_add = True ) # Дата створення 
    modified_at   =   models . DateTimeField ( auto_now = True ) # Дата останньої зміни 

    def   __str__ ( self )   ->   str :
        return   str ( self . name ) 

# Альтернативні поля, які також можуть бути додані:
# slug: для унікальних URL-адрес продуктів (unique=True)
# inventory: кількість товару на складі 


class Category(models.Model):
    name = models.CharField('Назва', max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField('Опис', blank=True)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='children',
        verbose_name='Батьківська категорія'
    )
    is_active = models.BooleanField('Активна', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Категорія'
        verbose_name_plural = 'Категорії'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class UserProfile(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone = models.CharField('Телефон', max_length=20, blank=True)
    date_of_birth = models.DateField('Дата народження', null=True, blank=True)
    
    class Meta:
        verbose_name = 'Профіль користувача'
        verbose_name_plural = 'Профілі користувачів'
    
    def __str__(self):
        return f"Профіль {self.user.username}"


class ShippingAddress(models.Model):
    """Адреса доставки"""
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='addresses'
    )
    full_name = models.CharField('ПІБ', max_length=200)
    phone = models.CharField('Телефон', max_length=20)
    
    # Адреса
    country = models.CharField('Країна', max_length=100, default='Україна')
    city = models.CharField('Місто', max_length=100)
    postal_code = models.CharField('Поштовий індекс', max_length=20)
    address_line1 = models.CharField('Адреса (рядок 1)', max_length=250)
    address_line2 = models.CharField('Адреса (рядок 2)', max_length=250, blank=True)
    
    is_default = models.BooleanField('За замовчуванням', default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Адреса доставки'
        verbose_name_plural = 'Адреси доставки'
        ordering = ['-is_default', '-created_at']
    
    def __str__(self):
        return f"{self.full_name} - {self.city}"
    
    def save(self, *args, **kwargs):
        """Якщо це адреса за замовчуванням, зробити інші не за замовчуванням"""
        if self.is_default:
            ShippingAddress.objects.filter(
                user=self.user, 
                is_default=True
            ).update(is_default=False)
        super().save(*args, **kwargs)


from django.db import models
from django.conf import settings # Для посилання на модель користувача 
# ... припускаючи, що Product вже визначений
from django.contrib.auth.models import User # Альтернативна модель користувача 

class Cart(models.Model):
    # Унікальний код для ідентифікації кошика (використовується, наприклад, для сесій анонімних користувачів) 
    cart_code = models.CharField(max_length=250) 
    # Прив'язка до користувача. Може бути null/blank для анонімних кошиків 
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True) 
    paid_status = models.BooleanField(default=False) # Статус оплати 
    created_at = models.DateTimeField(auto_now_add=True) 
    modified_at = models.DateTimeField(auto_now=True) 


class CartItem(models.Model):
    # Прив'язка до самого кошика (зовнішній ключ) 
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items') 
    # Прив'язка до продукту 
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1) # Кількість товару [12]
