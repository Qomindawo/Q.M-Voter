from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm


# Create your views here.
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f'Your account has been created! You are now able to log in!')
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})


@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            
            profile = p_form.save(commit = False)
            national_id = request.POST.get('national_id')
            passport_number = request.POST.get('passport_number')
 
            alphabet = "a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z".split(",")
            national_id = str(national_id).lower()
            passport_number = str(passport_number).lower()
            if national_id[-4] in alphabet and len(national_id) == 15:
                u_form.save()
                profile.save()
                messages.success(request, f'Your account has been updated')
                return redirect('profile')
            else:
                messages.error(request, 'Invalid Zimbabwean ID')
            if passport_number[:1] in alphabet and len(national_id) == 8:
                u_form.save()
                profile.save()
                messages.success(request, f'Your account has been updated')
                return redirect('profile')
            else:
                messages.error(request, 'Invalid Passport')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)
        if settings.GLOBAL_SETTINGS.get('default_image') in request.user.profile.image.path:
            messages.warning(request,
                             f'In order to be able to vote, please update your profile and provide a picture of your face!')
    return render(request, 'profile.html', {'u_form': u_form, 'p_form': p_form})
