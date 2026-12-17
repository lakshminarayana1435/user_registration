from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *

def registration(request):
    EUMFO = UserMF()
    EPMFO = profileMF()

    d = {'EUMFO': EUMFO, 'EPMFO': EPMFO}

    if request.method == 'POST' and request.FILES:
        NMUMFDO = UserMF(request.POST)
        NMPMFDO = profileMF(request.POST, request.FILES)

        if NMUMFDO.is_valid() and NMPMFDO.is_valid():

            MUFDO = NMUMFDO.save(commit=False)
            pw = NMUMFDO.cleaned_data['password']
            MUFDO.set_password(pw)
            MUFDO.save()

            MPFDO = NMPMFDO.save(commit=False)
            MPFDO.username = MUFDO
            MPFDO.save()

            return HttpResponse('registration is successful')

        else:
            return HttpResponse('invalid data')

    return render(request, 'registration.html', d)