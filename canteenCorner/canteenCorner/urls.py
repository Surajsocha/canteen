"""
URL configuration for canteenCorner project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from canteen import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.home,name="home"),
    path("about/",views.about,name="about"),
    path("menu/",views.menu,name="menu"),
    path("contacts/",views.contacts,name="contacts"),
    path("reservation/",views.reservation,name="reservation"),
    path("service/",views.service,name="service"),
    path("testimonial/",views.testiomnial,name="testimonial"),
    path("login/",views.login,name="login"),
    path("registration/",views.registration,name="registration"),
    path("profile/",views.profile,name="profile"),
    path("logout/",views.logoutuser,name="logout"),
    path("additem/",views.additems,name="additem"),
    path('fooddata/',views.fooddata,name="food-data"),
    path('foodedit/<int:id>/',views.foodedit,name="foodedit"),
    path('fooddelete/<int:id>',views.fooddelete,name="fooddelete"),
    # admin views
    path('foodtable/',views.foodtable,name="foodtable"),
    path('index/',views.adminindex,name="adminindex"),
    path('manage-client/',views.manage_client,name="manage-client"),
    path('manage-payment/',views.manage_payament,name="manage-payment"),
    path('pages-login/',views.pages_login,name="pages-login"),
    path('user-profile/',views.users_profile,name="user-profile"),
    path('review/',views.reviews,name="review"),
    path('user_password/',views.user_password,name="user_password"),
    path('addtocart/<int:food_id>/',views.addtocart,name="addtocart"),
    path('payment/',views.payment_page,name="payment"),
    path('confirm/<str:price>/<int:payment>',views.confirm,name="confirm"),
    path('delete/<int:id>',views.client_delete_data,name="delete"),
    path('viewcart/',views.viewcart,name="viewcart"),
    path("item_delete/<int:id>",views.item_delete,name="item_delete"),
    path('serch/',views.search_data,name="search"),
    path("cart-count/", views.cart_count, name="cart_count"),
    path("update-qty/<int:cart_id>/<str:action>/", views.update_quantity, name="update_quantity"),
    path('extra',views.extra,name="extra"),
    path('delete_payment/<int:id>',views.delete_payment,name="delete_payment"),
    path('order_show/',views.order_show,name="order_show"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),
    path(
    "order-status/<int:id>/<str:status>/",
    views.update_order_status,
    name="update_order_status"
),
    path("my-orders/", views.my_orders, name="my_orders"),
    path('notification/',views.notification,name="notification"),

    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
