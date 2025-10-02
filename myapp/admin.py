from django.contrib import admin
from .models import User
from .models import Upload
from .models import Feedback
from .models import Booking


# Register your models here.

admin.site.register(User)
admin.site.register(Upload)
admin.site.register(Feedback)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'artist', 'category', 'date', 'time', 'status')
    list_filter = ('status', 'category')