from django.urls import path # pyright: ignore[reportMissingModuleSource]
from .views import *
urlpatterns=[
    path('emp/',employee_display,name='emp'),
    path('pro/',prodcut_details,name='pro'),
    path('book/',Book_details,name='bok'),
    path('movie/',movie_details,name='movie'),
    path('stud/',studend_details,name='stude'),
    path('emp/delet/<int:em_id>/',employee_delete,name='empl'),
    path('emp/edit/<int:em_id>/',employe_edit,name='edit'),
    path('pro/delet/<int:pro_id>/',prodcut_delete,name='prod'),
    path('pro/edit/<int:pro_id>/',prodcut_edit,name='pro_edit'),

]