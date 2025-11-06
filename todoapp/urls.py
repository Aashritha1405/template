from django.urls import path 
from .views import * 

urlpatterns=[

    path('home/',Home,name="home"),
    path("create/",Create,name="create"),
    path("update/<id>",Update,name="update"),
    path("delete/<id>",Delete,name="delete")
]