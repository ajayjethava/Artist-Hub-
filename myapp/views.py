from urllib import request
from django.shortcuts import render, redirect
from .models import Feedback, User
from .models import Upload
import random
from django.core.mail import send_mail
from django.conf import settings
from .models import Booking
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone



def home(request):
    return render(request, 'home.html')


def index(request):
    user_id = request.session.get('user_id')
    user = User.objects.filter(id=user_id).first()  
    if not user:
        return redirect("login")  
    
    if user_id:
        user = User.objects.get(id=user_id)
        return render(request, 'index.html', {'myuser':user})
    else:
        return redirect('login')


def cindex(request):
    user_id = request.session.get('user_id')
    if user_id:
        user = User.objects.get(id=user_id)
        return render(request, 'cindex.html',{'myuser':user})
    else:
        return redirect('login')
    

def signup(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            msg = "eamil alorady exits !!"
            return render(request, 'signup.html' , {'msg':msg})
        
        except User.DoesNotExist:
            if request.POST['password'] == request.POST['cpassword']:
                user = User.objects.create(
                    name = request.POST['name'],
                    email = request.POST['email'],
                    password = request.POST['password'],
                    usertype = request.POST['usertype'],
                    selection = request.POST['selection'],
                    profile = request.FILES['profile']

                )

                msg = "signup sucessfully please login !!"
                return redirect('login')
            else:
                msg = "your password and confirm password not match !!"
                return render(request, 'signup.html', {'msg':msg})
    else:
        return render(request, 'signup.html')



def login(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])

            if user.password == request.POST['password']:
                request.session['email'] = user.email
                request.session['user_id'] = user.id
                request.session['profile'] = user.profile.url
                msg = "login sucessfully !!"
                
                if user.selection == "Art Lover":
                    return redirect('cindex')
                else:
                    return redirect('index')
            
            else:
                msg = 'Password not match !!'
                return render(request, 'signup.html', {'msg':msg})
            
        except User.DoesNotExist:
            msg = "email does not match !!"
            return render(request, 'login.html', {'msg':msg})
        
    else:
        return render(request, 'login.html')
    

def logout(request):
    request.session.pop('user_id',None)
    request.session.pop('email',None)
    return redirect('login')


def fpass(request):
    if request.method == "POST":
        try:
            user = User.objects.get(email=request.POST['email'])
            otp = random.randint(1001,9999)
            subject = 'OTP FOR Forgot Password'
            message = 'Hi'+user.name+'Your otp is :'+str(otp)
            email_from = settings.EMAIL_HOST_USER
            recipient_list = [user.email]
            send_mail(subject,message,email_from,recipient_list)
            request.session['email'] = user.email
            request.session['otp'] = otp
            return render(request, 'otp.html')
        except User.DoesNotExist:
            msg = "email does not exits !!"
            return render(request, 'fpass.html',{'msg':msg})
    else:
        return render(request, 'fpass.html')
            
    
   
def otp(request):
    if request.method == "POST":
        try:
                
            otp = int(request.session['otp'])
            uotp = int(request.POST['uotp'])

            if otp == uotp:
                request.session.pop('otp',None)
                return render(request, 'newpass.html')
            else:
                msg = "otp does not match !!"
                return render(request, 'otp.html',{'msg':msg})
            
        except User.DoesNotExist:
            pass

    else:
        return render(request, 'otp.html')
 
  
  
def newpass(request):
    if request.method == "POST":
        user = User.objects.get(email=request.session['email'])
        
        try:
            if request.POST['npassword'] == request.POST['cpassword']:
                user.password = request.POST['npassword']
                user.save()
                
                return redirect('login')
                
            else:
                msg  = "password and confirm password does not match !!"  
                return render(request, 'newpass.html', {'msg':msg})
            
        except User.DoesNotExist:
            return render(request, 'newpass.html')
    else:
        return render(request, 'newpass.html')     


  
def uprofile(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return render(request, 'login.html')  

    user = User.objects.get(id=user_id)

    if request.method == "POST":
        
        user.name = request.POST['name']
        
        if 'profile' in request.FILES:
            user.profile = request.FILES['profile']
        user.save()
        
        request.session['profile'] = user.profile.url           
        
        if user.selection == "Art Lover":
            return render(request, 'cindex.html', {'myuser': user})
        else:
            return render(request, 'index.html', {'myuser': user})
            
    return render(request, 'uprofile.html', {'myuser': user})

    

def categories(request):
    user_id = request.session.get('user_id')

    category_filter = request.GET.get('category', None)
    
    if user_id:
        user = User.objects.get(id=user_id)
    
        if category_filter:
            uploads = Upload.objects.filter(usertype=category_filter)
            return render(request, 'category_posts.html', {
                'myuser': user,
                'uploads': uploads,
                'category': category_filter
            })
        else:
            return render(request, 'categories.html', {'myuser': user})
    else:
        return redirect('login')


def artist_profile(request, artist_id):
    artist = User.objects.get(id=artist_id)
    uploads = Upload.objects.filter(user=artist)  

    return render(request, "artist_profile.html", {
        "artist": artist,
        "uploads": uploads
    })



def artist_category(request):
     user_id = request.session.get('user_id')
     if not user_id:
        return redirect('login')

     artist = User.objects.get(id=user_id)

     category_filter = request.GET.get('category', None)

     if category_filter:
        uploads = Upload.objects.filter(usertype=category_filter).exclude(user=artist)

        return render(request, "artist_category_posts.html", {
            "artist": artist,
            "uploads": uploads,
            "category": category_filter
        })
     else:
        return render(request, "artist_category.html", {"artist": artist})
    


def artistcpost(request,category):
      user_id = request.session.get("user_id")
      if not user_id:
        return redirect("login")

      current_user = User.objects.get(id=user_id)

      uploads = Upload.objects.filter(
        usertype=category
      ).exclude(user=current_user)

      return render(request, "artistcpost.html", {
        "category": category,
        "uploads": uploads
      })
   

def category_posts(request):
    return render(request, 'category_posts.html')



def feedback(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = User.objects.get(id=user_id)

    if request.method == "POST":
        artist_id = request.POST.get('fselection')
        artist = User.objects.get(id=artist_id)

        Feedback.objects.create(
            user=user,              
            fselection=artist_id,    
            ftitle=request.POST['ftitle'],
            comment=request.POST['comment']
        )
        
        if user.selection == "Art Lover":
            return render(request, 'cindex.html')
        else:
            return render(request, 'index.html')
        
    else:
        feed = Feedback.objects.filter(fselection=user.id)
        artists = User.objects.filter(selection="Artist")
        
        return render(request, 'feedback.html', {"feed": feed, "artists": artists})


    
def afeedback(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    artist = User.objects.get(id=user_id)

    if request.method == "POST":

        customer_id = request.POST.get('fselection')
        Feedback.objects.create(
            user=artist,         
            fselection=customer_id, 
            ftitle=request.POST['ftitle'],
            comment=request.POST['comment']
        )
        return redirect('afeedback')
    customers = User.objects.filter(selection="Art Lover")

    feed = Feedback.objects.filter(fselection=str(artist.id))
    for f in feed:
        try:
            f.artist_obj = User.objects.get(id=f.user.id)  
        except User.DoesNotExist:
            f.artist_obj = None

    return render(request, 'afeedback.html', {'feed': feed, 'artist': artist, 'customers': customers})


def gallery(request):
    user_id = request.session.get('user_id')
    
    if user_id:   
        user = User.objects.get(id=user_id)
        upload = Upload.objects.filter(user=user)
    else:
        upload = Upload.objects.all()
        
    return render(request, 'gallery.html', {'upload':upload})
   
   
def cgallery(request):
   user_id = request.session.get('user_id')
   if user_id:
       user = User.objects.get(id=user_id)
       upload = Upload.objects.all()
       
       return render(request, 'cgallery.html', {'upload':upload})
   else:
       return redirect('login')
   

def upload(request): 
    if request.method == "POST":
        
        user_id = request.session.get('user_id')  
        if not user_id:
            return redirect("login")  

        user = User.objects.get(id=user_id)
        
        if 'uprofile' not in request.FILES:
            msg = "Please select your post image!"
            return render(request, 'upload.html', {'msg': msg, 'category': user.usertype})

        Upload.objects.create(
            user=user,
            title=request.POST['title'],
            usertype = request.POST['usertype'],
            description=request.POST['description'],
            tags=request.POST['tags'],
            uprofile=request.FILES['uprofile']
        )
        return redirect('gallery')

    else:
        user_id = request.session.get('user_id')
        if not user_id:
            return redirect('login')
        
        user = User.objects.get(id=user_id)
        return render(request, "upload.html", {'category':user.usertype})
    


def customer_booking(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect("login")

    customer = User.objects.get(id=user_id)

    if request.method == "POST":
        artist_id = request.POST['artist']
        category = request.POST['category']
        date = request.POST['date']
        time = request.POST['time']
        details = request.POST['details']

        artist = User.objects.get(id=artist_id)

        Booking.objects.create(
            customer=customer,
            artist=artist,
            category=category,
            date=date,
            time=time,
            details=details,
            status="Pending"
        )
        return redirect("customer_booking")

    bookings = Booking.objects.filter(customer=customer).order_by('-created_at')
    artists = User.objects.filter(selection="Artist")
    return render(request, "customer_booking.html", {"bookings": bookings, "artists": artists})



def artist_booking(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect("login")

    artist = User.objects.get(id=user_id)

    bookings = Booking.objects.filter(artist=artist).order_by('-created_at')

    if request.method == "POST":
        booking_id = request.POST['booking_id']
        action = request.POST['action']
        booking = get_object_or_404(Booking, id=booking_id, artist=artist)

        if action == "confirm":
            booking.status = "Confirmed"
        elif action == "cancel":
            booking.status = "Cancelled"
        booking.save()
        return redirect("artist_booking")

    return render(request, "artist_booking.html", {"bookings": bookings})