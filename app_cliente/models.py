from django.db import models

class Cliente(models.Model):
    id_cliente = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    fecha_registro = models.DateField(auto_now_add=True)
    foto = models.ImageField(upload_to='img_clientes/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class Ventas(models.Model):
    id_ventas = models.AutoField(primary_key=True)
    fecha_venta = models.DateField(auto_now_add=True)
    id_cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='ventas')
    total_venta = models.DecimalField(max_digits=10, decimal_places=2)
    metodo_pago = models.CharField(max_length=50)
    id_empleado = models.IntegerField()
    id_producto = models.IntegerField()
    cantidad = models.IntegerField()

    def __str__(self):
        return f"Venta {self.id_ventas} - Cliente: {self.id_cliente.nombre} {self.id_cliente.apellido}"

    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"