"""
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

Integrantes del grupo:
-Michael Andrés Vergara Arismendi
-John Faber Bedoya Alvarez
-Juan Jose Mejia Jimenez
-Juan Manuel Muñoz Gómez

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
----------------------------------------------------
Archivo: admin.py
Descripción:
Configuración personalizada del panel administrativo de Django
para la gestión de catálogos y relaciones del sistema de gestión de pacientes.
----------------------------------------------------
Este archivo registra los modelos y define su visualización, filtros, búsquedas y organización.
"""

from django.contrib import admin
from .models import(
    Comunidad, PertenenciaEtnica, TipoDocumentoPaciente, OcupacionPaciente,
    MunicipioResidenciaActual, PrestadorServicio, Paises, CategoriaDiscapacidad,
    CausaAtencion, Modalidad, VialIngresoUsuario, CIE10, EnfermedadHuerfana,
    NacionalidadPaciente, DiscapacidadPaciente, VoluntadAnticipada,
    OposicionPresuncionDonacion, DiagnosticoIngreso, Paciente, ContactoServicioSalud
)

#==============================================================
#Configuración del panel administrativo
#==============================================================

admin.site.site_header = "Sistema de Salud"
admin.site.site_title = "Panel de Administración"
admin.site.index_title = "Panel de Control Principal"

#=============================================================
#Modelos base - Catálogos
#==============================================================

@admin.register(Comunidad)
class ComunidadAdmin(admin.ModelAdmin):
    #Administración del catálogo de Comunidades
    list_display = ('idComunidad', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('idComunidad',)
    fieldsets =(
        ('Información de la Comunidad',{
            'fields': ('idComunidad', 'descripcion')
        }),
    )

@admin.register(PertenenciaEtnica)
class PertenenciaEtnicaAdmin(admin.ModelAdmin):
    #Administración de las Pertenencias Étnicas
    list_display = ('idEtnia', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('idEtnia',)
    fieldsets =(
        ('Datos de Pertenencia Étnica',{
            'fields': ('idEtnia', 'descripcion')
        }),
    )

@admin.register(TipoDocumentoPaciente)
class TipoDocumentoPacienteAdmin(admin.ModelAdmin):
    #Administración de Tipos de Documento del Paciente
    list_display = ('tipoDocumento', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('tipoDocumento',)
    fieldsets =(
        ('Tipo de Documento',{
            'fields': ('tipoDocumento', 'descripcion')
        }),
    )

@admin.register(OcupacionPaciente)
class OcupacionPacienteAdmin(admin.ModelAdmin):
    #Administración de las Ocupaciones del Paciente
    list_display = ('codigoOcupacion', 'nombreOcupacion')
    search_fields = ('nombreOcupacion',)
    ordering = ('codigoOcupacion',)
    fieldsets = (
        ('Información de Ocupación',{
            'fields': ('codigoOcupacion', 'nombreOcupacion')
        }),
    )

@admin.register(MunicipioResidenciaActual)
class MunicipioResidenciaActualAdmin(admin.ModelAdmin):
    #Administración de los Municipios de Residencia Actual
    list_display = ('codigoMunicipioActual', 'nombreMunicipioActual')
    search_fields = ('nombreMunicipioActual',)
    ordering = ('codigoMunicipioActual',)
    fieldsets =(
        ('Datos del Municipio',{
            'fields': ('codigoMunicipioActual', 'nombreMunicipioActual')
        }),
    )

@admin.register(PrestadorServicio)
class PrestadorServicioAdmin(admin.ModelAdmin):
    #Administración de los Prestadores de Servicio
    list_display = ('codigoEntidad', 'nombreEntidad', 'EPS', 'IPS')
    search_fields = ('nombreEntidad',)
    list_filter = ('EPS', 'IPS')
    ordering = ('nombreEntidad',)
    fieldsets =(
        ('Identificación del Prestador',{
            'fields': ('codigoEntidad', 'nombreEntidad')
        }),
        ('Clasificación del Servicio',{
            'fields': ('EPS', 'IPS')
        }),
    )

@admin.register(Paises)
class PaisesAdmin(admin.ModelAdmin):
    #Administración del catálogo de Países
    list_display = ('codigoPais', 'nombrePais')
    search_fields = ('nombrePais',)
    ordering = ('nombrePais',)
    fieldsets =(
        ('Información del País',{
            'fields': ('codigoPais', 'nombrePais')
        }),
    )

@admin.register(CategoriaDiscapacidad)
class CategoriaDiscapacidadAdmin(admin.ModelAdmin):
    #Administración de Categorías de Discapacidad
    list_display = ('codigoDiscapacidad', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('codigoDiscapacidad',)
    fieldsets =(
        ('Datos de la Discapacidad',{
            'fields': ('codigoDiscapacidad', 'descripcion')
        }),
    )

@admin.register(CausaAtencion)
class CausaAtencionAdmin(admin.ModelAdmin):
    #Administración de Causas de Atención
    list_display = ('causaAtencion', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('causaAtencion',)
    fieldsets =(
        ('Datos de la Causa de Atención',{
            'fields': ('causaAtencion', 'descripcion')
        }),
    )

@admin.register(Modalidad)
class ModalidadAdmin(admin.ModelAdmin):
    #Administración de Modalidades de Servicio
    list_display = ('idModalidadServicio', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('idModalidadServicio',)
    fieldsets =(
        ('Modalidad del Servicio',{
            'fields': ('idModalidadServicio', 'descripcion')
        }),
    )

@admin.register(VialIngresoUsuario)
class VialIngresoUsuarioAdmin(admin.ModelAdmin):
    #Administración de Vías de Ingreso del Usuario
    list_display = ('idVialIngreso', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('idVialIngreso',)
    fieldsets =(
        ('Datos de la Vía de Ingreso',{
            'fields': ('idVialIngreso', 'descripcion')
        }),
    )

@admin.register(CIE10)
class CIE10Admin(admin.ModelAdmin):
    #Administración del catálogo CIE10
    list_display = ('codigoCIE10', 'descripcion')
    search_fields = ('descripcion', 'codigoCIE10')
    ordering = ('codigoCIE10',)
    fieldsets =(
        ('Código CIE10',{
            'fields': ('codigoCIE10', 'descripcion')
        }),
    )

@admin.register(EnfermedadHuerfana)
class EnfermedadHuerfanaAdmin(admin.ModelAdmin):
    #Administración de Enfermedades Huérfanas
    list_display = ('idEnferHuerfana', 'descripcion')
    search_fields = ('descripcion',)
    ordering = ('idEnferHuerfana',)
    fieldsets =(
        ('Datos de la Enfermedad',{
            'fields': ('idEnferHuerfana', 'descripcion')
        }),
    )

#==============================================================
#Modelos relacionales
#==============================================================

@admin.register(NacionalidadPaciente)
class NacionalidadPacienteAdmin(admin.ModelAdmin):
    #Administración de Nacionalidades del Paciente
    list_display = ('documentoComp', 'codigoPais')
    search_fields = ('documentoComp__documentoComp', 'codigoPais__nombrePais')
    ordering = ('documentoComp',)

@admin.register(DiscapacidadPaciente)
class DiscapacidadPacienteAdmin(admin.ModelAdmin):
    #Administración de Discapacidades del Paciente
    list_display = ('documentoComp', 'codigoDiscapacidad')
    search_fields = ('documentoComp__documentoComp',)
    ordering = ('documentoComp',)

@admin.register(VoluntadAnticipada)
class VoluntadAnticipadaAdmin(admin.ModelAdmin):
    #Administración de Voluntades Anticipadas
    list_display = ('codigoVoluntadAnticipada', 'documentoComp', 'fechaVolAnticipada', 'codigoEntidad')
    list_filter = ('fechaVolAnticipada',)
    search_fields = ('codigoVoluntadAnticipada', 'documentoComp__documentoComp')
    ordering = ('fechaVolAnticipada',)
    fieldsets =(
        ('Datos Generales',{
            'fields': ('codigoVoluntadAnticipada', 'documentoComp')
        }),
        ('Detalles de la Voluntad',{
            'fields': ('fechaVolAnticipada', 'codigoEntidad')
        }),
    )

@admin.register(OposicionPresuncionDonacion)
class OposicionPresuncionDonacionAdmin(admin.ModelAdmin):
    #Administración de Oposiciones a la Presunción de Donación
    list_display = ('manifiesto', 'documentoComp', 'fecha')
    list_filter = ('fecha',)
    search_fields = ('documentoComp__documentoComp',)
    ordering = ('fecha',)
    fieldsets =(
        ('Datos de la Oposición',{
            'fields': ('manifiesto', 'documentoComp', 'fecha')
        }),
    )

@admin.register(DiagnosticoIngreso)
class DiagnosticoIngresoAdmin(admin.ModelAdmin):
    #Administración de Diagnósticos de Ingreso
    list_display = ('codigoDiagnostico', 'nombreDiagnostico', 'codigoCIE10', 'numContacto')
    search_fields = ('nombreDiagnostico', 'codigoCIE10__descripcion')
    ordering = ('codigoDiagnostico',)
    fieldsets =(
        ('Datos del Diagnóstico',{
            'fields': ('codigoDiagnostico', 'nombreDiagnostico', 'codigoCIE10')
        }),
        ('Referencia del Paciente',{
            'fields': ('numContacto',)
        }),
    )

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    #Administración de Paciente
    list_display = ('documentoComp', 'primerNombre', 'primerApellido', 'sexoBiologico', 'fechaNacimiento', 'codigoEntidad')
    search_fields = ('documentoComp', 'primerNombre', 'primerApellido')
    list_filter = ('sexoBiologico', 'identidadGenero', 'codigoMunicipioActual', 'codigoEntidad')
    ordering = ('primerApellido',)
    fieldsets = (
        ('Identificación', {
            'fields': ('documentoComp', 'tipoDocumento')
        }),
        ('Datos personales', {
            'fields': (
                'primerNombre', 'segundoNombre', 'primerApellido', 'segundoApellido',
                'fechaNacimiento', 'sexoBiologico', 'identidadGenero'
            )
        }),
        ('Información adicional', {
            'fields': (
                'idEtnia', 'idComunidad', 'codigoMunicipioActual',
                'codigoOcupacion', 'codigoEntidad'
            )
        }),
    )

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"

@admin.register(ContactoServicioSalud)
class ContactoServicioSaludAdmin(admin.ModelAdmin):
    #Administración de Contacto salud
    list_display = ('numContacto', 'documentoComp', 'codigoEntidad', 'fechaHoraAtencion', 'estadoAtencion', 'clasificacionTriage')
    search_fields = ('numContacto', 'documentoComp__primerNombre', 'documentoComp__primerApellido')
    list_filter = ('codigoEntidad', 'causaAtencion', 'idModalidadServicio', 'estadoAtencion')
    ordering = ('-fechaHoraAtencion',)
    fieldsets = (
        ('Información general del contacto', {
            'fields': ('numContacto', 'documentoComp', 'fechaHoraAtencion', 'estadoAtencion')
        }),
        ('Detalles del servicio', {
            'fields': (
                'idVialIngreso', 'codigoEntidad', 'causaAtencion', 'idModalidadServicio',
                'entorno', 'clasificacionTriage', 'fechaTriage', 'grupoServicios'
            )
        }),
    )

    class Meta:
        verbose_name = "Contacto con el servicio de salud"
        verbose_name_plural = "Contactos con el servicio de salud"
