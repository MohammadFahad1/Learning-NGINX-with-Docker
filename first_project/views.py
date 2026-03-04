from django.shortcuts import render, redirect

def root_view(request):
    return redirect('/api/v1')