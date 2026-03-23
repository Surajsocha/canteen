from django.db import models


class userdata(models.Model):
    firstname = models.CharField(max_length=20)
    lastname = models.CharField(max_length=20)
    email = models.EmailField(null=True)
    phone = models.CharField(max_length=10)
    department = models.CharField(max_length=20)
    password = models.CharField(max_length=16, null=True)
    student_id = models.CharField(max_length=20)


class contact(models.Model):
    name = models.CharField(max_length=20)
    email = models.EmailField()
    subject = models.CharField(max_length=20)
    message = models.CharField(max_length=50)


class additem(models.Model):
    foodname = models.CharField(max_length=20)
    image = models.ImageField(upload_to='foodimg/')
    category = models.CharField(max_length=20)
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.foodname


class review(models.Model):
    user = models.ForeignKey(userdata, on_delete=models.CASCADE, null=True)
    rate = models.IntegerField()
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)


class admin_user(models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=100)


# ---------- CART ----------
class Addtocart(models.Model):
    username = models.ForeignKey(userdata, on_delete=models.CASCADE)
    fooddata = models.ForeignKey(additem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.fooddata.foodname}-{self.quantity}"

    def total_price(self):
        return self.fooddata.price * self.quantity


# ---------- ORDER ----------
class Payment(models.Model):
    username = models.ForeignKey(userdata, on_delete=models.CASCADE)
    total_price = models.PositiveIntegerField(null=True)
    time = models.CharField(max_length=50, null=True)
    created = models.DateTimeField(auto_now_add=True, null=True)
    payment_status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username.firstname} - ₹{self.total_price}"


class PaymentItem(models.Model):
    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name="items"
    )
    fooddata = models.ForeignKey(additem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.fooddata.foodname} x {self.quantity}"


# ---------- ORDER CONFIRM ----------
class OrderConfirm(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('out_delivery', 'Out Delivery'),
        ('delivered', 'Delivered'),
        ('rejected', 'Rejected'),
    )

    payment = models.ForeignKey(Payment, on_delete=models.CASCADE,null=True)
    created = models.DateTimeField(auto_now_add=True)
    room=models.CharField(max_length=10,null=True)
    department=models.CharField(max_length=20,null=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

