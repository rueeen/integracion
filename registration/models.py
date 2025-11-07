from django.db import models
from django.contrib.auth.models import User

def default_rol():
    rol, created = Rol.objects.get_or_create(nombre='Cliente')
    return rol.id

# Create your models here.
class Rol(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nombre
    
class Perfil(models.Model):
    avatar = models.ImageField(upload_to='avatar', null=True, blank=True)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.ForeignKey(Rol, on_delete=models.RESTRICT, default=default_rol)
    
    def __str__(self):
        return self.usuario.username