from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
# Create your models here.

#custom model for creating account/user
class MyAccountManager(BaseUserManager):
    #for user
    def create_user(self, first_name, last_name, username, email, password=None):
        if not email: #if email is not entered then raise error
            raise ValueError('User must have an email address')
        if not username:
            raise ValueError('User must have an username')
        
        user= self.model(
            email = self.normalize_email(email), #if entered capital letter email address then it will cnvert it into small normalize it
            username = username,
            first_name = first_name,
            last_name = last_name,
        )

        user.set_password(password)#to set password (in-built function)
        user.save(using=self._db)
        return user
    
    #for superuser
    def create_superuser(self, first_name, last_name, email, username, password):
        user = self.create_user(
            email = self.normalize_email(email),
            username = username,  
            password = password,
            first_name = first_name,
            last_name = last_name,
        )

        #set all permission to true for super_user
        user.is_admin = True
        user.is_staff = True
        user.is_active = True
        user.is_superadmin = True
        user.save(using=self._db)
        return user

#for Account
class Account(AbstractBaseUser):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=True)
    email = models.CharField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=100)

    #REQUIRED
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)

    USERNAME_FIELD = 'email' #user can login through email not default username
    REQUIRED_FIELDS = ['username','first_name', 'last_name'] #custom required fields

    objects = MyAccountManager() #tell accounts that we are using my account manager

    def __str__(self):
        return self.email
    
    #mandotary (tell if user is admin then can do anychanges)
    def has_perm(self, perm, object=None):
        return self.is_admin
    
    def has_module_perms(self, add_label):
        return True #always be true