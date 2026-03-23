from django.shortcuts import render,redirect
from canteen.models import userdata,contact,additem,review,admin_user, Addtocart,Payment,PaymentItem,OrderConfirm
from django.contrib.sessions.models import Session
from django.http import HttpResponse,JsonResponse

def home(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id)  
        return render(request,"index.html")
    return redirect(login)

def about(request):
     if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        return render(request,"about.html")
     return redirect(login)
    

def menu(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        data=additem.objects.all()
        return render(request,"menu.html",{'data':data})
    return redirect(login)

def contacts(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        if request.method =="POST":
            name=request.POST.get('name')
            email=request.POST.get('email')
            subject=request.POST.get('subject')
            message=request.POST.get('message')
            print(name,email,subject,message)
            data = contact.objects.create(name=name,email=email,subject=subject,message=message)
            data.save()
            return redirect(contacts)
        return render(request,"contacts.html")
    return redirect(login)

def reservation(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        return render(request,"reservation.html")
    return redirect(login)

def service(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        return render(request,"service.html")
    return redirect(login)

def testiomnial(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        return render(request,"testimonial.html")
    return redirect(login)

def profile(request):
    if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id)  
        return render(request,"profile.html",{'user':user})
    return redirect(login)

def login(request):
    if request.session.get('userid'):
        return redirect(home)
    if request.method == "POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        print(email,password)
        user= userdata.objects.filter(email=email,password=password).first()
        if user:
            request.session['userid']=user.id
            request.session['email']=user.email
            return redirect(home)
        else:
            error="username and password is not matched"
            return render(request,"login.html",{'error':error})
    return render(request,"login.html")

def registration(request):
    if request.session.get('userid'):
        return redirect(home)
    if request.method == "POST":
        firstname =request.POST.get("first_name")
        lastname =request.POST.get("last_name")
        email =request.POST.get("email")
        phone =request.POST.get("phone")
        student_id =request.POST.get("student_id")
        department =request.POST.get("department")
        password=request.POST.get("password")
        password2=request.POST.get("confirm_password")  
        if userdata.objects.filter(email = email).first():
            error="this email is already exists"
            return render(request,"registration.html",{'error':error}) 
        if password != password2:
            error1="password is not matched"
            return render(request,"registration.html",{'error1':error1})     
        print(firstname,lastname,email,phone,student_id,department)
        data= userdata.objects.create(firstname=firstname,lastname=lastname,email=email,phone=phone,student_id=student_id,department=department,password=password)
        data.save()
        return redirect(login)
    return render(request,"registration.html")

def logoutuser(request):
    request.session.flush()
    return redirect(login)

def additems(request):
    if request.method =="POST":
        food_name= request.POST.get("food_name")
        food_img= request.FILES["food_image"]
        category= request.POST.get("category")
        price= request.POST.get("price")
        description= request.POST.get("description")
        print(food_name,food_img,category,price,description)
        data=additem.objects.create(foodname=food_name,image=food_img,category=category,price=price,description=description)
        data.save()
        return redirect(menu)
    return render(request,"additem.html")

def fooddata(request):
    food= additem.objects.all()
    return render(request,"adminuser/manage-food.html",{'food':food})

def foodedit(request,id):
    data=additem.objects.get(id=id)
    if request.method == "POST":
        data.foodname = request.POST.get('food_name')
        img =request.FILES['food_image']
        if img :
         data.image = img
        data.category = request.POST.get('category')
        data.price = request.POST.get('price')
        data.description = request.POST.get('description')
        data.save()
    return render(request,"foodedit.html",{'data':data})

def fooddelete(request,id):
    data=additem.objects.get(id=id)
    data.delete()
    return redirect(foodtable)

def adminindex(request):
    if request.session.get("admin_id"):

        return render(request,"adminuser/index.html")
    return redirect(pages_login)

def manage_client(request):
    if request.session.get("admin_id"):
        user=userdata.objects.all()
        return render(request,"adminuser/manage-client.html",{'user':user})
    return redirect(pages_login)

def manage_payament(request):
    if request.session.get("admin_id"):
        data=PaymentItem.objects.all()
        return render(request,"adminuser/manage-payment.html",{'data':data})
    return redirect(pages_login)

def delete_payment(request,id):
    data=PaymentItem.objects.get(id=id)
    data.delete()
    return redirect (manage_payament)
def order_show(request):
    if request.session.get("admin_id"):
        return render(request,"adminuser/showorder.html")
    return redirect(pages_login)

def pages_login(request):
    if request.method == "POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        print(username,password)
        if admin_user.objects.filter(username=username,password=password).first():
            user=admin_user.objects.filter(username=username,password=password).first()
            request.session["admin_id"]=user.id
            return redirect(adminindex)
    return render(request,"adminuser/pages-login.html")

def users_profile(request):
    user=admin_user.objects.get(id=request.session.get("admin_id"))
    return render(request,"adminuser/users-profile.html",{'user':user})

def foodtable(request):
    data=additem.objects.all()
    return render(request,"adminuser/foodtable.html",{'data':data})

def reviews(request):
    user=review.objects.all()
    if request.method == "POST":
        userid=userdata.objects.get(id=request.session.get("userid"))
        rate=request.POST.get("rating")   
        reviewss=request.POST.get("comment")   
        print(rate,reviewss,userid)  
        data=review.objects.create(rate=rate,message=reviewss,user=userid)
        data.save()
        return redirect(reviews)
    return render(request,"review.html",{'user':user})

from flask_bcrypt import generate_password_hash
def user_password(request):
    password="hirva123"
    password_h=generate_password_hash(password).decode()
    return HttpResponse(password_h)

from django.http import JsonResponse

def addtocart(request, food_id):
    if request.session.get("userid"):

        if request.method == "POST":
            user = userdata.objects.get(id=request.session.get('userid'))
            food = additem.objects.get(id=food_id)

            cart, created = Addtocart.objects.get_or_create(
                username=user,
                fooddata=food
            )

            if not created:
                cart.quantity += 1
                cart.save()

            return JsonResponse({
                "status": "success",
                "quantity": cart.quantity
            })
        return JsonResponse({"status": "invalid_request_method"})

    return JsonResponse({"status": "login_required"})


def update_quantity(request, cart_id, action):
    if request.session.get("userid"):
        cart_item = Addtocart.objects.get(id=cart_id)

        if action == "plus":
            cart_item.quantity += 1

        elif action == "minus" and cart_item.quantity > 1:
            cart_item.quantity -= 1

        cart_item.save()

        return redirect(viewcart)

    return redirect(login)



def cart_count(request):
    if request.session.get("userid"):
        user = userdata.objects.get(id=request.session.get("userid"))
        count = Addtocart.objects.filter(username=user).count()
        return JsonResponse({"count": count})

    return JsonResponse({"count": 0})

def viewcart(request):
    if request.session.get('userid'):
        user = userdata.objects.get(id=request.session.get('userid'))
        cart = Addtocart.objects.filter(username=user).all()
        if cart:
            cart_item = cart
            total_price= sum(item.total_price() for item in cart_item)
            tax=total_price/100*5
            sub_totle=total_price-tax
            return render(request,"addtocart.html",{'user':user,'cart':cart_item,'total_price':total_price,'tax':tax,'sub_totle':sub_totle})
        else:
            return render(request,"addtocart.html")
    return redirect(login)
def item_delete(request,id):
    if request.session.get('userid'):
        # user=userdata.objects.get(id=request.session.get('userid'))
        item=Addtocart.objects.get(id=id)
        item.delete()
        return redirect(viewcart)
    return redirect(login)
    
        
def payment_page(request):
    if not request.session.get('userid'):
        return redirect(login)

    user = userdata.objects.get(id=request.session.get('userid'))

    if request.method == "POST":
        total_price = eval(request.POST.get('total_price'))
        pickup_time = request.POST.get('pickup_time')
        room=request.POST.get('class_room')
        department=request.POST.get('department')
        # create payment
        payment = Payment.objects.create(
            username=user,
            total_price=total_price,
            time=pickup_time
        )

        cart_items = Addtocart.objects.filter(username=user)

        for item in cart_items:
            PaymentItem.objects.create(
                payment=payment,
                fooddata=item.fooddata,
                quantity=item.quantity
            )

        OrderConfirm.objects.create(payment=payment)

        cart_items.delete()

        return render(request, "fake_payment.html", {
            'user': user,
            'payment': payment,'total_price':total_price
        })

    return redirect(viewcart)



def confirm(request,price,payment):
    print(payment)
    confirm=OrderConfirm.objects.filter(payment=payment)
    user = userdata.objects.get(id=request.session.get('userid'))
    room=request.POST.get('class_room')
    department=request.POST.get('department')
    confirm.room=room
    confirm.department=department
    
    return render(request,"order_confirmation.html",{'user':user,'price':price}) 
 
def client_delete_data(request,id):
    data = userdata.objects.get(id=id)
    data.delete()
    return redirect(manage_client)

def search_data(request):
    query=request.GET.get('q1')
    pro= additem.objects.all()
    if query :
        pro =additem.objects.filter(foodname__icontains = query)
    return render(request,"menu.html",{'data':pro,'query': query})  
 
def extra(request):
      if request.session.get('userid'): 
        id=request.session.get('userid')
        user=userdata.objects.get(id=id) 
        data=additem.objects.all()
        return render(request,"extra menu.html",{'data':data})

def admin_logout(request):
    request.session.flush()
    return redirect(pages_login)
def order_show(request):
    data = OrderConfirm.objects.all().order_by('-id')
    return render(request, "adminuser/order_show.html", {'data': data})

def update_order_status(request, id, status):
    order = OrderConfirm.objects.get(id=id)

    # security: only valid status
    allowed = ['approved', 'rejected', 'out_delivery', 'delivered']
    if status in allowed:
        order.status = status
        order.save()

    return redirect(order_show)

def my_orders(request):
    if not request.session.get('userid'):
        return redirect(login)

    user = userdata.objects.get(id=request.session.get('userid'))

    orders = OrderConfirm.objects.filter(
        payment__username=user
    ).order_by('-id')

    return render(request, "my_orders.html", {
        "user": user,
        "orders": orders
    })
    
def notification(request):
    noti=OrderConfirm.objects.filter(status='pending').count()
    return JsonResponse({'noti':noti})