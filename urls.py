from django.contrib import admin
from django.urls import path
from items import views
# 🆕 নতুন ইমপোর্ট: জ্যাঙ্গোর বিল্ট-ইন অথেন্টিকেশন ভিউস
from django.contrib.auth import views as auth_views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.item_list, name='item_list'),
    path('claim/<int:item_id>/', views.claim_item, name='claim_item'), 
    
    # ক্লেম এক্সেপ্ট এবং রিজেক্ট ইউআরএল
    path('claim/accept/<int:claim_id>/', views.accept_claim, name='accept_claim'),
    path('claim/reject/<int:claim_id>/', views.reject_claim, name='reject_claim'),

    # 🆕 নতুন অথেন্টিকেশন ইউআরএল সমূহ:
    # ১. লগইন পেজ (জ্যাঙ্গোর বিল্ট-ইন ভিউ)
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    
    # ২. লগআউট পেজ (লগআউট হওয়ার পর অটোমেটিক ড্যাশবোর্ডে ব্যাক করবে)
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='item_list'), name='logout'),
    
    # ৩. রেজিস্ট্রেশন বা সাইন-আপ পেজ (আমাদের views.py এর তৈরি করা ফাংশন)
    path('accounts/register/', views.register, name='register'),
]