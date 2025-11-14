
from django.db import models

"""
===============================================================
MÓDULO: MODELOS BASE DEL SISTEMA DE GESTIÓN DE PACIENTES
===============================================================
Este módulo define las entidades principales de referencia (catálogos)
usadas en el sistema de información de salud.

Corresponde a la primera parte del modelo E-R validado en la Etapa 1.

Cada clase representa una tabla en la base de datos.
Todas tienen:
    - Clave primaria (PK)
    - Atributos descriptivos
    - Clase Meta para configuración
    - Método __str__() para mostrar datos legibles
===============================================================
"""

#==============================================================
#Entidad: Comunidad
#--------------------------------------------------------------
#Representa la comunidad a la que pertenece el paciente.
#Ejemplo: indígena, afrodescendiente, raizal, ROM, etc.
#==============================================================

class Comunidad(models.Model):
    idComunidad = models.CharField(max_length=3, primary_key=True)
    descripcion = models.CharField(max_length=200, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Comunidad"
        verbose_name_plural = "Comunidades"
        ordering = ['idComunidad']
        db_table = 'Comunidad'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: PertenenciaEtnica
#--------------------------------------------------------------
#Define el grupo étnico declarado por el paciente.
#Ejemplo: mestizo, indígena, afrocolombiano, etc.
# ==============================================================

class PertenenciaEtnica(models.Model):
    idEtnia = models.CharField(max_length=2, primary_key=True)
    descripcion = models.CharField(max_length=200, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Pertenencia étnica"
        verbose_name_plural = "Pertenencias étnicas"
        ordering = ['idEtnia']
        db_table = 'PertenenciaEtnica'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: TipoDocumentoPaciente
#--------------------------------------------------------------
#Contiene los tipos de documento de identificación aceptados.
#Ejemplo: CC(Cédula de Ciudadanía), TI(Tarjeta de Identidad), CE(Cédula de Extranjería), etc.
#==============================================================

class TipoDocumentoPaciente(models.Model):
    tipoDocumento = models.CharField(max_length=2, primary_key=True, verbose_name="Tipo de documento")
    descripcion = models.CharField(max_length=30, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Tipo de documento del paciente"
        verbose_name_plural = "Tipos de documento del paciente"
        ordering = ['tipoDocumento']
        db_table = 'TipoDocumentoPaciente'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: OcupacionPaciente
#--------------------------------------------------------------
#Almacena las ocupaciones codificadas según la CIUO-88.
#==============================================================

class OcupacionPaciente(models.Model):
    codigoOcupacion = models.CharField(max_length=4, primary_key=True, verbose_name="Codigo de ocupacion")
    nombreOcupacion = models.CharField(max_length=200, verbose_name="Nombre de ocupacion")

    class Meta:
        verbose_name = "Ocupación del paciente"
        verbose_name_plural = "Ocupaciones del paciente"
        ordering = ['codigoOcupacion']
        db_table = 'OcupacionPaciente'

    def __str__(self):
        return self.nombreOcupacion


#==============================================================
#Entidad: MunicipioResidenciaActual
#--------------------------------------------------------------
#Representa el municipio donde actualmente reside el paciente.
#Se codifica con los códigos DANE.
#==============================================================

class MunicipioResidenciaActual(models.Model):
    codigoMunicipioActual = models.CharField(max_length=5, primary_key=True, verbose_name="Codigo municipio actual")
    nombreMunicipioActual = models.CharField(max_length=200, verbose_name="Nombre municipio actual")

    class Meta:
        verbose_name = "Municipio de residencia actual"
        verbose_name_plural = "Municipios de residencia actual"
        ordering = ['codigoMunicipioActual']
        db_table = 'MunicipioResidenciaActual'

    def __str__(self):
        return self.nombreMunicipioActual


#==============================================================
#Entidad: PrestadorServicio
#--------------------------------------------------------------
#Define las entidades prestadoras de servicios de salud (EPS o IPS).
#==============================================================

class PrestadorServicio(models.Model):
    codigoEntidad = models.CharField(max_length=12, primary_key=True, verbose_name="Codigo entidad")
    nombreEntidad = models.CharField(max_length=200, verbose_name="Nombre entidad")
    EPS = models.BooleanField(default=False)
    IPS = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Prestador de servicio"
        verbose_name_plural = "Prestadores de servicio"
        ordering = ['nombreEntidad']
        db_table = 'PrestadorServicio'

    def __str__(self):
        return self.nombreEntidad


#==============================================================
# Entidad: Paises
#--------------------------------------------------------------
#Contiene los países codificados según norma ISO-3166.
#==============================================================

class Paises(models.Model):
    codigoPais = models.CharField(max_length=3, primary_key=True)
    nombrePais = models.CharField(max_length=200)

    class Meta:
        verbose_name = "País"
        verbose_name_plural = "Países"
        ordering = ['nombrePais']
        db_table = 'Paises'

    def __str__(self):
        return self.nombrePais


#==============================================================
#Entidad: CategoriaDiscapacidad
#--------------------------------------------------------------
#Define las categorías de discapacidad posibles.
#==============================================================

class CategoriaDiscapacidad(models.Model):
    codigoDiscapacidad = models.CharField(max_length=2, primary_key=True, verbose_name="Codigo discapacidad")
    descripcion = models.CharField(max_length=200, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Categoría de discapacidad"
        verbose_name_plural = "Categorías de discapacidad"
        ordering = ['codigoDiscapacidad']
        db_table = 'CategoriaDiscapacidad'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: CausaAtencion
#--------------------------------------------------------------
#Lista las causas por las que un usuario consulta servicios de salud.
#==============================================================

class CausaAtencion(models.Model):
    causaAtencion = models.CharField(max_length=2, primary_key=True, verbose_name='Causa de Atencion')
    descripcion = models.CharField(max_length=255, verbose_name="Descripción")

    class Meta:
        verbose_name = "Causa de atención"
        verbose_name_plural = "Causas de atención"
        ordering = ['causaAtencion']
        db_table = 'CausaAtencion'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: Modalidad
#--------------------------------------------------------------
#Define la modalidad del servicio prestado (ej. urgencias, hospitalización, etc.).
#==============================================================

class Modalidad(models.Model):
    idModalidadServicio = models.CharField(max_length=2, primary_key=True)
    descripcion = models.CharField(max_length=255, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Modalidad de servicio"
        verbose_name_plural = "Modalidades de servicio"
        ordering = ['idModalidadServicio']
        db_table = 'Modalidad'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: VialIngresoUsuario
#--------------------------------------------------------------
#Indica la vía por la cual el paciente ingresa al servicio (ej. remisión, urgencia, etc.).
#==============================================================

class VialIngresoUsuario(models.Model):
    idVialIngreso = models.CharField(max_length=2, primary_key=True)
    descripcion = models.CharField(max_length=255, verbose_name='Descripción')

    class Meta:
        verbose_name = "Vía de ingreso del usuario"
        verbose_name_plural = "Vías de ingreso del usuario"
        ordering = ['idVialIngreso']
        db_table = 'VialIngresoUsuario'

    def __str__(self):
        return self.descripcion


#==============================================================
#Entidad: CIE10
#--------------------------------------------------------------
#Catálogo de diagnósticos y causas de enfermedad (norma CIE-10).
#==============================================================

class CIE10(models.Model):
    codigoCIE10 = models.CharField(max_length=4, primary_key=True, verbose_name="Codigo CIE10")
    descripcion = models.CharField(max_length=255, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Código CIE10"
        verbose_name_plural = "Códigos CIE10"
        ordering = ['codigoCIE10']
        db_table = 'CIE10'

    def __str__(self):
        return f"{self.codigoCIE10} - {self.descripcion}"


#==============================================================
# Entidad: EnfermedadHuérfana
#--------------------------------------------------------------
#Contiene los códigos de enfermedades raras o huérfanas reconocidas.
#==============================================================

class EnfermedadHuerfana(models.Model):
    idEnferHuerfana = models.CharField(max_length=4, primary_key=True)
    descripcion = models.CharField(max_length=255, verbose_name= 'Descripción')

    class Meta:
        verbose_name = "Enfermedad huérfana"
        verbose_name_plural = "Enfermedades huérfanas"
        ordering = ['idEnferHuerfana']
        db_table = 'EnfermedadHuerfana'

    def __str__(self):
        return self.descripcion

#----------------------------------------------------------------------------------------------------------------------#
#======================================================================================================================#
#----------------------------------------------------------------------------------------------------------------------#

#==============================================================
#Entidad: Paciente
#--------------------------------------------------------------
#Representa los datos personales básicos del paciente.
#Esta es la entidad central del sistema.
#==============================================================

#---------
# * on_delete=models.PROTECT * es para evitar que se borre el registro si hay otros que lo usan.
# * on_delete=models.SET_NULL * en lugar de borrar al paciente, le pone el valor NULL en esa relación. Solo funciona si el campo permite null=True.
# * on_delete=models.CASCADE * si eliminas el registro padre, también se borran los hijos relacionados.
# * unique_together = * se usa para evitar duplicados combinando varios campos.
# * models.AutoField * es un campo entero que se incrementa automáticamente cada vez que insertas un nuevo registro en la tabla.
#--------

class Paciente(models.Model):
    documentoComp = models.CharField(max_length=20, primary_key=True, verbose_name="Documento completo")
    #-------
    #-FK
    tipoDocumento = models.ForeignKey('TipoDocumentoPaciente', on_delete=models.CASCADE,
                                      verbose_name="Tipo de documento", db_column='tipoDocumento')
    #-
    idEtnia = models.ForeignKey('PertenenciaEtnica', on_delete=models.SET_NULL, null=True, blank=True,
                                verbose_name="Pertenencia étnica", db_column='idEtnia')
    #-
    idComunidad = models.ForeignKey('Comunidad', on_delete=models.SET_NULL, null=True, blank=True,
                                    verbose_name="Comunidad", db_column='idComunidad')
    #-
    codigoMunicipioActual = models.ForeignKey('MunicipioResidenciaActual', on_delete=models.SET_NULL, null=True,
                                              blank=True, verbose_name="Municipio de residencia actual", db_column='codigoMunicipioActual')
    #-
    codigoOcupacion = models.ForeignKey('OcupacionPaciente', on_delete=models.SET_NULL, null=True, blank=True,
                                        verbose_name="Ocupación del paciente", db_column='codigoOcupacion')
    #-
    codigoEntidad = models.ForeignKey('PrestadorServicio', on_delete=models.SET_NULL, null=True, blank=True,
                                      verbose_name="Prestador asociado", db_column='codigoEntidad')
    #-----------
    primerApellido = models.CharField(max_length=60, verbose_name="Primer Apellido")
    segundoApellido = models.CharField(max_length=60, blank=True, null=True, verbose_name="Segundo Apellido")
    primerNombre = models.CharField(max_length=60, verbose_name="Primer Nombre")
    segundoNombre = models.CharField(max_length=60, blank=True, null=True, verbose_name="Segundo Nombre")
    fechaNacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    sexoBiologico = models.CharField(max_length=2, verbose_name='Sexo Biologico', choices=[('M', 'Masculino'), ('F', 'Femenino'), ('I', 'Indeterminado/Intersexual')])
    identidadGenero = models.CharField(max_length=2, verbose_name='Identidad de Genero' ,choices=[('C', 'Cisgénero'),
                                                                                                  ('T', 'Transgénero'), ('N', 'Neutro'), ('No', 'No lo declara')], default='C')
    #Cisgénero es que la persona se siente identificada con su sexo biológico.

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
        ordering = ['primerApellido', 'primerNombre']
        db_table = 'Paciente'

    def __str__(self):
        return f"{self.primerNombre} {self.primerApellido} ({self.documentoComp})"


#==============================================================
#Entidad: NacionalidadPaciente
#NOTA: esta entidad ya de por si conecta a Paciente con País, así que no veo razón para que haya el FK de Paises en Paciente.
#--------------------------------------------------------------
#Relaciona al paciente con uno o varios países de nacionalidad.
#==============================================================

class NacionalidadPaciente(models.Model):
    documentoComp = models.ForeignKey('Paciente', on_delete=models.CASCADE, verbose_name="Paciente", db_column='documentoComp')
    codigoPais = models.ForeignKey('Paises', on_delete=models.PROTECT, verbose_name="País", db_column='codigoPais')

    class Meta:
        verbose_name = "Nacionalidad del paciente"
        verbose_name_plural = "Nacionalidades de los pacientes"
        db_table = 'NacionalidadPaciente'
        unique_together = ('documentoComp', 'codigoPais')

    def __str__(self):
        return f"{self.documentoComp} - {self.codigoPais}"


#==============================================================
#Entidad: DiscapacidadPaciente
#--------------------------------------------------------------
#Asocia al paciente con categorías de discapacidad.
#==============================================================

class DiscapacidadPaciente(models.Model):
    documentoComp = models.ForeignKey('Paciente', on_delete=models.CASCADE, verbose_name="Paciente", db_column='documentoComp')
    codigoDiscapacidad = models.ForeignKey('CategoriaDiscapacidad',
                                           on_delete=models.PROTECT, verbose_name="Categoría de discapacidad", db_column='codigoDiscapacidad')

    class Meta:
        verbose_name = "Discapacidad del paciente"
        verbose_name_plural = "Discapacidades de los pacientes"
        db_table = 'DiscapacidadPaciente'
        unique_together = ('documentoComp', 'codigoDiscapacidad')

    def __str__(self):
        return f"{self.documentoComp} - {self.codigoDiscapacidad}"


#==============================================================
#Entidad: VoluntadAnticipada
#--------------------------------------------------------------
#Documento legal donde el paciente expresa su voluntad anticipada.
#==============================================================

class VoluntadAnticipada(models.Model):
    documentoComp = models.ForeignKey('Paciente', on_delete=models.CASCADE, verbose_name="Paciente", db_column='documentoComp')
    codigoVoluntadAnticipada = models.CharField(max_length=20, primary_key=True)
    documentoVoluntadAnticipada = models.CharField(max_length=2) #01:Si - 02: No
    fechaVolAnticipada = models.DateField()
    codigoEntidad = models.ForeignKey('PrestadorServicio', on_delete=models.PROTECT, verbose_name="Entidad registrada", db_column='codigoEntidad')

    class Meta:
        verbose_name = "Voluntad anticipada"
        verbose_name_plural = "Voluntades anticipadas"
        ordering = ['codigoVoluntadAnticipada']
        db_table = 'VoluntadAnticipada'

    def __str__(self):
        return f"{self.documentoVoluntadAnticipada} - {self.codigoVoluntadAnticipada} - {self.documentoComp} ({self.fechaVolAnticipada})"


#==============================================================
#Entidad: OposicionPresuncionDonacion
#--------------------------------------------------------------
#Registra la oposición del paciente a la presunción legal de donación.
#==============================================================

class OposicionPresuncionDonacion(models.Model):
    documentoComp = models.ForeignKey('Paciente', on_delete=models.CASCADE, verbose_name="Paciente", db_column='documentoComp')
    manifiesto = models.CharField(max_length=2, primary_key=True) #01:Si - 02: No
    fecha = models.DateField()

    class Meta:
        verbose_name = "Oposición a presunción de donación"
        verbose_name_plural = "Oposiciones a presunción de donación"
        ordering = ['manifiesto']
        db_table = 'OposicionPresuncionDonacion'

    def __str__(self):
        return f"{self.manifiesto} - {self.documentoComp} ({self.fecha})"


#==============================================================
# Entidad: ContactoServicioSalud
#--------------------------------------------------------------
#Registra la atención o contacto del paciente con el servicio.
#==============================================================

class ContactoServicioSalud(models.Model):

    idContacto = models.AutoField(primary_key=True)
    numContacto = models.CharField(max_length=20, unique=True, verbose_name='Número de contacto')
    #Fk
    idVialIngreso = models.ForeignKey('VialIngresoUsuario', on_delete=models.PROTECT, verbose_name = "Vía de ingreso del usuario", db_column='idVialIngreso')
    codigoEntidad = models.ForeignKey('PrestadorServicio', on_delete=models.PROTECT, verbose_name="Prestador asociado", db_column='codigoEntidad')
    causaAtencion = models.ForeignKey('CausaAtencion', on_delete=models.PROTECT, verbose_name = "Causa de atención", db_column='causaAtencion')
    idModalidadServicio = models.ForeignKey('Modalidad', on_delete=models.PROTECT, verbose_name = "Modalidad de servicio", db_column='idModalidadServicio')
    documentoComp = models.ForeignKey('Paciente', on_delete=models.CASCADE, verbose_name="Paciente", db_column='documentoComp')
    #-
    fechaHoraAtencion = models.DateTimeField(verbose_name='Fecha y Hora de Atención')
    entorno = models.CharField(max_length=2, choices=[('01', 'Hogar'), ('02', 'Comunitario'),
                                                      ('03', 'Escolar'), ('04', 'Laboral'), ('05', 'Institucional')]) #01: hogar, 02: Comunitario, etc.
    estadoAtencion = models.CharField(max_length=30, verbose_name='Estado de Atencion', choices=[('01', 'Atención en curso'), ('02', 'Atención finalizada'),
                                               ('03', 'Alta a domicilio'),('04', 'Remitido a otro servicio'), ('05', 'Cancelada')])
    clasificacionTriage = models.CharField(max_length=2, choices=[('01', 'Triage I'), ('02', 'Triage II'), ('03', 'Triage III'), ('04', 'Triage IV'), ('05', 'Triage V')], verbose_name='Clasificacion Triage') #01: triage I, etc.
    fechaTriage = models.DateField(verbose_name='Fecha Triage')
    grupoServicios = models.CharField(max_length=2, verbose_name="Grupo de Servicios",
                                      choices=[('01', 'Consulta externa'), ('02', 'Apoyo diagnóstico y complementación terapéutica'),
                                               ('03', 'Internación'),('04', 'Quirúrgico'), ('05', 'Atención inmediata')])

    class Meta:
        verbose_name = "Contacto con el servicio de salud"
        verbose_name_plural = "Contactos con el servicio de salud"
        ordering = ['numContacto']
        db_table = 'ContactoServicioSalud'

    def __str__(self):
        return f"Contacto #{self.numContacto} - Paciente: {self.documentoComp}"


#==============================================================
#Entidad: DiagnosticoIngreso
#--------------------------------------------------------------
# Registro del diagnóstico del paciente al ingreso del servicio.
#==============================================================

class DiagnosticoIngreso(models.Model):
    codigoDiagnostico = models.CharField(max_length=4, primary_key=True)
    nombreDiagnostico = models.CharField(max_length=200)
    tipoDiagnostico = models.CharField(max_length=2) #01 Impresión diagnóstica, etc
    numContacto = models.ForeignKey('ContactoServicioSalud', on_delete=models.CASCADE,
                                    verbose_name = "Contacto con el servicio de salud", db_column='numContacto')
    codigoCIE10 = models.ForeignKey('CIE10', on_delete=models.PROTECT, verbose_name = "Código CIE10", db_column='codigoCIE10')
    idEnferHuerfana = models.ForeignKey('EnfermedadHuerfana',
                                        on_delete=models.SET_NULL, null=True, blank=True, verbose_name = "Enfermedad huérfana", db_column='idEnferHuerfana')

    class Meta:
        verbose_name = "Diagnóstico de ingreso"
        verbose_name_plural = "Diagnósticos de ingreso"
        ordering = ['codigoDiagnostico']
        db_table = 'DiagnosticoIngreso'

    def __str__(self):
        return f"{self.codigoDiagnostico} - {self.codigoCIE10}"
