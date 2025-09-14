from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Players_data(models.Model):
    image=models.ImageField(upload_to='api/images')
    name=models.CharField(max_length=200)
    style=models.CharField(max_length=100)
    team=models.CharField(max_length=100)    
    base_price=models.DecimalField(max_digits=10,decimal_places=2)
    sold_price=models.DecimalField(max_digits=10,decimal_places=2)
    c_team=models.CharField(max_length=200)
    c_price=models.DecimalField(max_digits=10,decimal_places=2)
    next_price=models.DecimalField(max_digits=10,decimal_places=2)
    not_interested_count = models.IntegerField(default=0)
    not_interested_users = models.JSONField(default=list,blank=True) 
    login_users = models.JSONField(default=list,blank=True) 
    unsold_type = models.IntegerField(default=0)
    repet = models.IntegerField(default=0)
    team_logo_bid = models.URLField(max_length=500, blank=True, null=True)
    
    def __str__(self):
        return self.name
    
class Team_data(models.Model):
    logo=models.ImageField(upload_to='api/images')
    name=models.CharField(max_length=300)
    ruppes=models.DecimalField(max_digits=13,decimal_places=2)
    
    def __str__(self):
        return self.name
    

class News(models.Model):
    headline=models.CharField(max_length=250)
    date=models.DateField(null=True)
    desciption=models.CharField(max_length=800)

    def __str__(self):
        return self.headline

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"