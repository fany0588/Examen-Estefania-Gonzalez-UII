from django.shortcuts import render, get_object_or_404, redirect
from .models import Cliente, Ventas
from .forms import ClienteForm

def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_cliente.html', {'clientes': clientes})

def detalle_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id_cliente=cliente_id)
    return render(request, 'detalle_cliente.html', {'cliente': cliente})

def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_cliente:listar_cliente')
    else:
        form = ClienteForm()
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': 'Crear Cliente'})

def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id_cliente=cliente_id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, request.FILES, instance=cliente)  
        if form.is_valid():
            form.save()
            return redirect('app_cliente:detalle_cliente', cliente_id=cliente.id_cliente)
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': 'Editar Cliente'})

def borrar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id_cliente=cliente_id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('app_cliente:listar_cliente')
    return render(request, 'confirmar_borrar.html', {'cliente': cliente})