from django.db import models
from django.conf import settings
from datetime import datetime

def person_photo_path(instance, filename):
    """Fonction pour définir le chemin de sauvegarde des photos"""
    # Utiliser la date et le matricule pour créer un nom unique
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # Récupérer l'extension du fichier
    if '.' in filename:
        ext = filename.split('.')[-1]
        filename = f"{instance.matricule}_{timestamp}.{ext}"
    else:
        filename = f"{instance.matricule}_{timestamp}"
    
    return f'photos/personnes/{filename}'

class Person(models.Model):
    # Définir les choix pour le grade



   

  
 
 
  
  





    GRADE_CHOICES = [
        ('insPri1cl', 'InsPri1cl'),
        ('insPri2cl', 'InsPri2cl'),
        ('insPri3cl', 'InsPri3cl'),
        ('ins1cl', 'Ins1cl'),
        ('ins2cl', 'Ins2cl'),
        ('ins3cl', 'Ins3cl'),
        ('mousPri1cl', 'MousPri1cl'),
        ('mousPri2cl', 'MousPri2cl'),
        ('mous1cl', 'Mous1cl'),
        ('mous2cl', 'Mous2cl'),
        ('briChef', 'BriChef'),
        ('brig', 'Brig'),
        ('moukha', 'Moukha'),
    ]
    
    SITUATION_CHOICES = [
        ('célibataire', 'Célibataire'),
        ('marié', 'Marié'),
        ('divorcé', 'Divorcé'),
        ('veuve', 'Veuve'),
        ('indéfini', 'Indéfini'),
    ]
    
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='persons')
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    matricule = models.CharField(max_length=100 ,unique=True)
    date_naissance = models.DateField()
    situation_familiale = models.CharField(max_length=100, choices=SITUATION_CHOICES)
    grade = models.CharField(max_length=100, choices=GRADE_CHOICES, default='mousaid')
    photo = models.ImageField(upload_to=person_photo_path, blank=True, null=True, verbose_name="Photo")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.matricule}) - {self.get_grade_display()}"
    
    class Meta:
        ordering = ['-created_at']