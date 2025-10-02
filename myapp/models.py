from django.db import models
from django.utils import timezone

# Create your models here.


class User(models.Model):

    User_choice = (
        ('Artist','Artist'),
        ('Art Lover', 'Art Lover')
    )
    
    name = models.CharField(max_length=50)
    email = models.EmailField()
    password = models.CharField(max_length=50)
    usertype = models.CharField(max_length=50, default="other")
    selection = models.CharField(max_length=50, choices=User_choice, default="Artist")
    profile = models.ImageField(default="", upload_to="profile/")

    def __str__(self):
        return f"{self.name}"
    
  
    
class Upload(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    usertype = models.CharField(max_length=50, default="other")
    description = models.CharField(max_length=50)
    tags = models.CharField(max_length=50)
    uprofile = models.ImageField(default="", upload_to="uprofile/")

    
    def __str__(self):
        return f"{self.title}"
    

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # customer
    fselection = models.CharField(max_length=50, default="other")
    ftitle = models.CharField(max_length=100)
    comment = models.TextField()

    def __str__(self):
        return f"{self.ftitle}"

    
class Booking(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    )

    customer = models.ForeignKey(User, related_name="customer_bookings", on_delete=models.CASCADE)
    artist = models.ForeignKey(User, related_name="artist_bookings", on_delete=models.CASCADE)
    category = models.CharField(max_length=100)   # photography, painting etc
    date = models.DateField()
    time = models.TimeField()
    details = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Booking by {self.customer.name} for {self.artist.name} - {self.status}"