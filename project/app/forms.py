from django import forms # pyright: ignore[reportMissingModuleSource]
from .models import *
class prodcutfrom(forms.ModelForm):
    class Meta:
        model= Product
        fields ="__all__"