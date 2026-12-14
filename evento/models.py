
from django.db import models
from django.db.models.functions import Now

from academico.models import Titulado


class Sala(models.Model):
    id_sala = models.AutoField(primary_key=True)

    nombre = models.CharField(max_length=255, null=True, blank=True)
    descripcion = models.TextField(null=True, blank=True)
    url_ubicacion = models.CharField(max_length=500, null=True, blank=True)
    capacidad = models.IntegerField(null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = '"evento"."psg_sala"'

    def __str__(self):
        return self.nombre or ""


class Nivel(models.Model):
    id_nivel = models.AutoField(primary_key=True)

    sala = models.ForeignKey(
        Sala,
        on_delete=models.DO_NOTHING,
        db_column="id_sala",
        related_name="niveles",
        null=True,
        blank=True,
        db_index=False,
    )

    nombre = models.CharField(max_length=255, null=True, blank=True)
    nro_nivel = models.IntegerField(null=True, blank=True)
    descripcion = models.TextField(null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = '"evento"."psg_nivel"'

    def __str__(self):
        return self.nombre or ""


class Sector(models.Model):
    id_sector = models.AutoField(primary_key=True)

    nivel = models.ForeignKey(
        Nivel,
        on_delete=models.DO_NOTHING,
        db_column="id_nivel",
        related_name="sectores",
        null=True,
        blank=True,
        db_index=False,
    )

    nombre = models.CharField(max_length=255, null=True, blank=True)
    codigo = models.CharField(max_length=50, null=True, blank=True)
    orden = models.IntegerField(null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = '"evento"."psg_sector"'

    def __str__(self):
        return self.nombre or ""


class Butaca(models.Model):
    id_butaca = models.AutoField(primary_key=True)

    sector = models.ForeignKey(
        Sector,
        on_delete=models.DO_NOTHING,
        db_column="id_sector",
        related_name="butacas",
        null=True,
        blank=True,
        db_index=False,
    )

    fila = models.CharField(max_length=50, null=True, blank=True)
    numero = models.IntegerField(null=True, blank=True)
    codigo = models.CharField(max_length=50, null=True, blank=True)
    posicion_x = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    posicion_y = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
    )
    rotacion = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        null=True,
        blank=True,
    )
    estado = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = '"evento"."psg_butaca"'

    def __str__(self):
        return self.codigo or ""


class TipoEvento(models.Model):
    id_tipo_evento = models.AutoField(primary_key=True)

    nombre = models.CharField(max_length=255, null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = '"evento"."psg_tipo_evento"'

    def __str__(self):
        return self.nombre or ""


class Evento(models.Model):
    id_evento = models.AutoField(primary_key=True)

    tipo_evento = models.ForeignKey(
        TipoEvento,
        on_delete=models.DO_NOTHING,
        db_column="id_tipo_evento",
        related_name="eventos",
        null=True,
        blank=True,
        db_index=False,
    )

    nombre = models.CharField(max_length=255, null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)
    fecha_creacion = models.DateTimeField(
        db_default=Now(),
        null=True,
        blank=True,
    )
    id_usuario_registro = models.IntegerField()

    class Meta:
        db_table = '"evento"."psg_evento"'

    def __str__(self):
        return self.nombre or ""


class HorarioEvento(models.Model):
    id_horario_evento = models.AutoField(primary_key=True)

    evento = models.ForeignKey(
        Evento,
        on_delete=models.DO_NOTHING,
        db_column="id_evento",
        related_name="horarios",
        null=True,
        blank=True,
        db_index=False,
    )

    sala = models.ForeignKey(
        Sala,
        on_delete=models.DO_NOTHING,
        db_column="id_sala",
        related_name="horarios",
        null=True,
        blank=True,
        db_index=False,
    )

    fecha = models.DateField(null=True, blank=True)
    hora_inicio = models.TimeField(null=True, blank=True)
    hora_fin = models.TimeField(null=True, blank=True)
    estado = models.CharField(max_length=30, null=True, blank=True)
    fecha_creacion = models.DateTimeField(
        db_default=Now(),
        null=True,
        blank=True,
    )
    id_usuario_registro = models.IntegerField()

    class Meta:
        db_table = '"evento"."psg_horario_evento"'

    def __str__(self):
        return f"Horario {self.id_horario_evento}"


class AsignacionButaca(models.Model):
    id_asignacion_butaca = models.AutoField(primary_key=True)

    horario_evento = models.ForeignKey(
        HorarioEvento,
        on_delete=models.DO_NOTHING,
        db_column="id_horario_evento",
        related_name="asignaciones",
        db_index=False,
    )

    butaca = models.ForeignKey(
        Butaca,
        on_delete=models.DO_NOTHING,
        db_column="id_butaca",
        related_name="asignaciones",
        db_index=False,
    )

    titulado = models.ForeignKey(
        Titulado,
        on_delete=models.DO_NOTHING,
        db_column="id_titulado",
        related_name="asignaciones_butaca",
        db_index=False,
    )

    hora_llegada = models.TimeField(null=True, blank=True)
    estado_asistencia = models.CharField(max_length=30, null=True, blank=True)
    estado_asignacion_butaca = models.CharField(
        max_length=30,
        null=True,
        blank=True,
    )
    fecha_creacion = models.DateTimeField(
        db_default=Now(),
        null=True,
        blank=True,
    )
    id_usuario_registro = models.IntegerField()

    class Meta:
        db_table = '"evento"."psg_asignacion_butaca"'
        constraints = [
            models.UniqueConstraint(
                fields=["horario_evento", "titulado"],
                name="uq_asig_horario_titulado",
            ),
            models.UniqueConstraint(
                fields=["horario_evento", "butaca"],
                name="uq_asig_horario_butaca",
            ),
        ]

    def __str__(self):
        return f"Asignación {self.id_asignacion_butaca}"
