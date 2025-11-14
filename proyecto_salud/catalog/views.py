from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Paciente, ContactoServicioSalud
from .forms import PacienteForm, ContactoServicioSaludForm

#================================================================
#MÓDULO DE GESTIÓN DE PACIENTES
#================================================================

@login_required
def pacientes(request):
    lista_pacientes = Paciente.objects.all().order_by('primerApellido')
    form = None
    editar = None
    ver = None

    #Crear nuevo paciente
    if request.method == 'POST' and 'crear' in request.POST:
        form = PacienteForm(request.POST)
        if form.is_valid():
            documento = form.cleaned_data['documentoComp']
            #Verifica si ya existe un paciente con ese documento
            if Paciente.objects.filter(documentoComp=documento).exists():
                messages.error(request, 'El paciente con este documento ya está registrado.')
            else:
                form.save()
                messages.success(request, 'Paciente creado correctamente.')
                return redirect('pacientes')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')

    #Editar paciente
    elif request.method == 'POST' and 'editar' in request.POST:
        documento = request.POST.get('documentoComp')
        paciente = get_object_or_404(Paciente, pk=documento)
        form = PacienteForm(request.POST, instance=paciente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Paciente actualizado correctamente.')
            return redirect('pacientes')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')

    #Eliminar paciente
    elif request.method == 'POST' and 'eliminar' in request.POST:
        paciente = get_object_or_404(Paciente, pk=request.POST.get('documentoComp'))
        paciente.delete()
        messages.warning(request, 'Paciente eliminado correctamente.')
        return redirect('pacientes')

    #Cargar formulario para edición
    elif 'editar_id' in request.GET:
        editar = get_object_or_404(Paciente, pk=request.GET.get('editar_id'))
        form = PacienteForm(instance=editar)

    #Ver paciente (solo lectura)
    elif 'ver_id' in request.GET:
        ver = get_object_or_404(Paciente, pk=request.GET.get('ver_id'))
        form = PacienteForm(instance=ver)
        # Desactivar los campos para que no se puedan editar
        for campo in form.fields.values():
            campo.widget.attrs['readonly'] = True
            campo.widget.attrs['disabled'] = True

    #Si no hay acción, mostramos formulario vacío
    if form is None:
        form = PacienteForm()

    return render(request, 'catalog/pacientes.html', {
        'pacientes': lista_pacientes,
        'form': form,
        'editar': editar,
        'ver': ver
    })

#================================================================
#MÓDULO DE CONTACTO CON SERVICIO DE SALUD
#================================================================

@login_required
def contacto_salud(request):
    contactos = ContactoServicioSalud.objects.select_related('documentoComp').order_by('-fechaHoraAtencion')
    form = None
    editar = None
    ver = None

    #Crear nuevo contacto
    if request.method == 'POST' and 'crear' in request.POST:
        form = ContactoServicioSaludForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contacto creado correctamente.')
            return redirect('contacto_salud')

    #Editar contacto
    elif request.method == 'POST' and 'editar' in request.POST:
        contacto = get_object_or_404(ContactoServicioSalud, pk=request.POST.get('idContacto'))
        form = ContactoServicioSaludForm(request.POST, instance=contacto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contacto actualizado correctamente.')
            return redirect('contacto_salud')

    #Eliminar contacto
    elif request.method == 'POST' and 'eliminar' in request.POST:
        contacto = get_object_or_404(ContactoServicioSalud, pk=request.POST.get('idContacto'))
        contacto.delete()
        messages.warning(request, 'Contacto eliminado correctamente.')
        return redirect('contacto_salud')

    #Ver contacto
    elif 'ver_id' in request.GET:
        ver = get_object_or_404(ContactoServicioSalud, pk=request.GET.get('ver_id'))
        form = ContactoServicioSaludForm(instance=ver)
        for field in form.fields.values():
            field.widget.attrs['readonly'] = True
            field.widget.attrs['disabled'] = True

    #Editar contacto
    elif 'editar_id' in request.GET:
        editar = get_object_or_404(ContactoServicioSalud, pk=request.GET.get('editar_id'))
        form = ContactoServicioSaludForm(instance=editar)

    #Si no hay acción, formulario vacío
    if not form:
        form = ContactoServicioSaludForm()

    return render(request, 'catalog/contacto_salud.html', {
        'contactos': contactos,
        'form': form,
        'editar': editar,
        'ver': ver
    })
