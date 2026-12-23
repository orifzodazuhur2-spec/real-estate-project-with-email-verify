from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Property


@login_required(login_url='login')
def property_list(request):
    properties = Property.objects.select_related('user').all().order_by('-created_at')
    return render(request, 'properties/property_list.html', {'properties': properties})


@login_required(login_url='login')
def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'properties/property_detail.html', {'property': property})


@login_required(login_url='login')
def property_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '')
        description = request.POST.get('description', '')
        price = request.POST.get('price', '')
        city = request.POST.get('city', '')
        address = request.POST.get('address', '')
        rooms = request.POST.get('rooms', '')
        area = request.POST.get('area', '')
        image = request.FILES.get('image')

        if not title or not description or not price or not city or not address or not rooms or not area or not image:
            return render(request, 'properties/property_create.html', {
                'error': 'All fields are required',})

        property = Property.objects.create(
            title=title,
            description=description,
            price=Decimal(price),
            city=city,
            address=address,
            rooms=int(rooms),
            area=int(area),
            image=image,
            user=request.user,
        )
        return redirect('property_detail', property.pk)

    return render(request, 'properties/property_create.html')


@login_required(login_url='login')
def property_update(request, pk):
    property = get_object_or_404(Property, pk=pk)
    if property.user != request.user:
        return redirect('property_detail', property.pk)

    if request.method == 'POST':
        title = request.POST.get('title', '')
        description = request.POST.get('description', '')
        price = request.POST.get('price', '')
        city = request.POST.get('city', '')
        address = request.POST.get('address', '')
        rooms = request.POST.get('rooms', '')
        area = request.POST.get('area', '')

        if not title or not description or not price or not city or not address or not rooms or not area:
            return render(request, 'properties/property_update.html', {
                'error': 'All fields are required',
                'property': property,
            })
        property.title = title
        property.description = description
        property.price = Decimal(price)
        property.city = city
        property.address = address
        property.rooms = int(rooms)
        property.area = int(area)
        image = request.FILES.get('image')
        if image:
            property.image = image
        property.save()
        return redirect('property_detail', property.pk)

    return render(request, 'properties/property_update.html', {'property': property})


@login_required(login_url='login')
def property_delete(request, pk):
    property = get_object_or_404(Property, pk=pk)
    if property.user != request.user:
        return redirect('property_detail', property.pk)

    if request.method == 'POST':
        property.delete()
        return redirect('home')

    return render(request, 'properties/property_delete.html', {'property': property})
