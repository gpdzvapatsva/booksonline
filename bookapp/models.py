from django.db import models

# Create your models here.
class Books(models.Model):
    title=models.CharField(max_length=50)
    author=models.CharField(max_length=50, primary_key=True)
    price=models.DecimalField(max_digits=6, decimal_places=2)
    genre=models.CharField(max_length=50)
    stock=models.IntegerField()

    def __str__(self):
        return (f'title :{self.title}, author:{self.author}, price:{self.price}, genre:{self.genre}, stock:{self.stock}'
                f'')
