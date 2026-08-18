from app import app
from models import db, ProductoFisico, ProductoDigital, ProductoPerecible, Usuario

with app.app_context():
    db.drop_all()
    db.create_all()

    admin = Usuario(nombre='Admin', email='admin@tienda.com', rol='admin')
    admin.set_password('admin123')
    cliente = Usuario(nombre='Cliente', email='cliente@tienda.com', rol='cliente')
    cliente.set_password('cliente123')
    db.session.add_all([admin, cliente])

    p1 = ProductoFisico(codigo='FIS001', nombre='Audífonos Bluetooth', precio_base=25.00, stock=40, peso_kg=0.3, costo_envio_por_kg=2.50, imagen='default.png')
    p2 = ProductoDigital(codigo='DIG001', nombre='Curso de Python', precio_base=40.00, stock=999, licencia='personal', imagen='default.png')
    p3 = ProductoPerecible(codigo='PER001', nombre='Caja de fresas', precio_base=8.00, stock=15, dias_para_vencer=2, imagen='default.png')

    db.session.add_all([p1, p2, p3])
    db.session.commit()