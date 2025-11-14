from django import forms
from .models import Paciente, ContactoServicioSalud

#================================================================
# FORMULARIO: Paciente
#---------------------------------------------------------------
#Usado para crear, actualizar y eliminar pacientes.
#================================================================

class PacienteForm(forms.ModelForm):
    class Meta:
        model = Paciente
        fields = [
            'documentoComp', 'tipoDocumento', 'idEtnia', 'idComunidad',
            'codigoMunicipioActual', 'codigoOcupacion', 'codigoEntidad',
            'primerApellido', 'segundoApellido', 'primerNombre', 'segundoNombre',
            'fechaNacimiento', 'sexoBiologico', 'identidadGenero'
        ]
        widgets = {
            'documentoComp': forms.TextInput(attrs={'class': 'form-control'}),
            'tipoDocumento': forms.Select(attrs={'class': 'form-select'}),
            'idEtnia': forms.Select(attrs={'class': 'form-select'}),
            'idComunidad': forms.Select(attrs={'class': 'form-select'}),
            'codigoMunicipioActual': forms.Select(attrs={'class': 'form-select'}),
            'codigoOcupacion': forms.Select(attrs={'class': 'form-select'}),
            'codigoEntidad': forms.Select(attrs={'class': 'form-select'}),
            'primerApellido': forms.TextInput(attrs={'class': 'form-control'}),
            'segundoApellido': forms.TextInput(attrs={'class': 'form-control'}),
            'primerNombre': forms.TextInput(attrs={'class': 'form-control'}),
            'segundoNombre': forms.TextInput(attrs={'class': 'form-control'}),
            'fechaNacimiento': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'sexoBiologico': forms.Select(attrs={'class': 'form-select'}),
            'identidadGenero': forms.Select(attrs={'class': 'form-select'}),
        }


#================================================================
#FORMULARIO: Contacto con el servicio de salud
# --------------------------------------------------------------
#Usado para crear, actualizar y eliminar registros de contacto.
#================================================================

class ContactoServicioSaludForm(forms.ModelForm):
    class Meta:
        model = ContactoServicioSalud
        fields = [
            'numContacto', 'idVialIngreso', 'codigoEntidad', 'causaAtencion',
            'idModalidadServicio', 'documentoComp', 'fechaHoraAtencion',
            'entorno', 'estadoAtencion', 'clasificacionTriage',
            'fechaTriage', 'grupoServicios'
        ]
        widgets = {
            'numContacto': forms.TextInput(attrs={'class': 'form-control'}),
            'idVialIngreso': forms.Select(attrs={'class': 'form-select'}),
            'codigoEntidad': forms.Select(attrs={'class': 'form-select'}),
            'causaAtencion': forms.Select(attrs={'class': 'form-select'}),
            'idModalidadServicio': forms.Select(attrs={'class': 'form-select'}),
            'documentoComp': forms.Select(attrs={'class': 'form-select'}),
            'fechaHoraAtencion': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'entorno': forms.Select(attrs={'class': 'form-select'}),
            'estadoAtencion': forms.Select(attrs={'class': 'form-select'}),
            'clasificacionTriage': forms.Select(attrs={'class': 'form-select'}),
            'fechaTriage': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'grupoServicios': forms.Select(attrs={'class': 'form-select'}),
        }
