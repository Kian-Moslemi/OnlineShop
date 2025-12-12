from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self,phone_number,password=None,**extra_fields):
        if not phone_number:
            raise ValueError('شماره تلفن اجباریه')
    
        user = self.model(phone_number=phone_number,**extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self.db)
        return user
    def create_superuser(self,phone_number,password=None,**extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)
        extra_fields.setdefault('is_active',True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('is_staff=True باید باشه')
        
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('is_superuser=True باید باشه')
        
        if extra_fields.get('is_active') is not True:
            raise ValueError('is_active=True باید باشه')
        

        return self.create_user(phone_number,password,**extra_fields)



class User(AbstractUser):
    username = None
    phone_number = models.CharField(max_length=120,unique=True)

    USERNAME_FIELD = 'phone_number'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.phone_number
