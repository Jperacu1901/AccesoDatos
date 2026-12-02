import mysql.connector
from mysql.connector import Error

try:

  conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="techcorp_db"
  )

  if conexion.is_connected():
    cursor = conexion.cursor()

    # Ejercicio A-1

    # sql = """
    #     INSERT INTO departamentos (nombre, ciudad, presupuesto_anual)
    #     VALUES (%s, %s, %s)
    # """

    # datos = ("Soporte Técnico", "Málaga", 140000.00)
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---NUEVO DEPARTAMENTO---")
    # print(f"Departamento: {datos[0]} | Ciudad: {datos[1]} | Presupuesto: {datos[2]} € | ID asignado: {cursor.lastrowid}")

    # Ejercicio A-2

    # sql = """
    #     INSERT INTO clientes (nombre_empresa, ciudad, pais, sector)
    #     VALUES (%s, %s, %s, %s)
    # """
    # nuevos_clientes = [
    #     ("TechNorte S.A.", "Bilbao", "España", "Industria"),
    #     ("DataSur Consulting", "Granada", "España", "Consultoría")
    # ]
    # cursor.executemany(sql, nuevos_clientes)
    # conexion.commit()

    # print("---NUEVOS CLIENTES INSERTADOS---")
    # for cli in nuevos_clientes:
    #     print(f"Empresa: {cli[0]} | Ciudad: {cli[1]} | País: {cli[2]} | Sector: {cli[3]}")
    # print(f"Total de clientes añadidos: {cursor.rowcount}")

    # Ejercicio A-3

    # sql = """
    #     INSERT INTO empleados (nombre, apellidos, email, puesto, salario, fecha_alta, activo, departamento_id)
    #     VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    # """
    # datos = ("Mateo", "Luna Morales", "mluna@techcorp.es", "Tecnico soporte", 25000.00, "2026-11-20", 1, 7)
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---NUEVO EMPLEADO---")
    # print(f"Empleado: {datos[0]} {datos[1]} | Email: {datos[2]} | Puesto: {datos[3]} | Salario: {datos[4]} € | Departamento ID: {datos[7]} | ID asignado: {cursor.lastrowid}")

    # Ejercicio B-4

    # sql = """
    #     UPDATE empleados
    #     SET salario = salario + %s
    #     WHERE email = %s
    # """
    # datos = (1500.00, "mluna@techcorp.es")
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---ACTUALIZACION SALARIO---")
    # print(f"Filas actualizadas: {cursor.rowcount}")

    # sql2 = """
    #     SELECT nombre, apellidos, email, salario
    #     FROM empleados
    #     WHERE email = %s
    # """
    # cursor.execute(sql2, ("mluna@techcorp.es",))
    # empleado = cursor.fetchone()
    
    # if empleado:
    #     print(f"Empleado: {empleado[0]} {empleado[1]} | Email: {empleado[2]} | Nuevo salario: {empleado[3]} €")

    # Ejercicio B-5

    # sql = """
    #     UPDATE clientes
    #     SET ciudad = %s
    #     WHERE nombre_empresa = %s
    # """
    # datos = ("Cádiz", "DataSur Consulting")
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---CAMBIO DE CIUDAD---")
    # print(f"Cliente: {datos[1]} | Nueva ciudad: {datos[0]} | Filas actualizadas: {cursor.rowcount}")

    # Ejercicio C-6

    # sql = """
    #     DELETE FROM clientes
    #     WHERE nombre_empresa = %s
    # """
    # datos = ("TechNorte S.A.",)
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---ELIMINAR CLIENTE---")
    # print(f"Cliente eliminado: {datos[0]} | Filas eliminadas: {cursor.rowcount}")

    # Ejercicio C-7

    # sql = """
    #     DELETE FROM empleados
    #     WHERE email = %s
    # """
    # datos = ("mluna@techcorp.es",)
    # cursor.execute(sql, datos)
    # conexion.commit()

    # print("---ELIMINAR EMPLEADO---")
    # print(f"Empleado eliminado: {datos[0]} | Filas eliminadas: {cursor.rowcount}")

    # Ejercicio D-8

    # sql1 = """
    # # CREATE TABLE IF NOT EXISTS reuniones (
    # #     id INT AUTO_INCREMENT PRIMARY KEY,
    # #     titulo VARCHAR(100) NOT NULL,
    # #     fecha DATE NOT NULL,
    # #     proyecto_id INT,
    # #     FOREIGN KEY (proyecto_id) REFERENCES proyectos (id) ON DELETE CASCADE
    # # ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    # # """
    # cursor.execute(sql1)
    # print("---CREAR TABLA REUNIONES---")
    # print("Tabla reuniones creada")

    # sql2 = """
    #     INSERT INTO reuniones (titulo, fecha, proyecto_id)
    #     VALUES (%s, %s, %s)
    # """
    # nuevas_reuniones = [
    #   ("REUNION 1", "2026-12-05", 1),
    #   ("REUNION 2", "2026-12-05", 3)
    # ]
    # cursor.executemany(sql2, nuevas_reuniones)
    # conexion.commit()

    # print("---REUNIONES INSERTADAS---")
    # for reu in nuevas_reuniones:
    #     print(f"Título: {reu[0]} | Fecha: {reu[1]} | Proyecto ID: {reu[2]}")
    # print(f"Total de reuniones insertadas: {cursor.rowcount}")

    # Ejercicio D-9
    # sql1 = "ALTER TABLE reuniones ADD COLUMN sala VARCHAR(50)"
    # cursor.execute(sql_alter)
    # print("---MODIFICAR TABLA REUNIONES---")
    # print("Columna 'sala' añadida correctamente.")

    # sql_update = """
    #     UPDATE reuniones
    #     SET sala = %s
    #     WHERE id = %s
    # """
    # datos = ("Sala Jerez", 1)
    # cursor.execute(sql_update, datos)
    # conexion.commit()

    # print("---ACTUALIZAR SALA---")
    # print(f"Filas actualizadas: {cursor.rowcount}")

    # sql2 = """
    #     SELECT id, titulo, fecha, proyecto_id, sala
    #     FROM reuniones
    # """
    # cursor.execute(sql2)
    # reuniones = cursor.fetchall()

    # print("---LISTADO DE REUNIONES---")
    # for reu in reuniones:
    #     print(f"ID: {reu[0]} | Título: {reu[1]} | Fecha: {reu[2]} | Proyecto ID: {reu[3]} | Sala: {reu[4]}")

    # Ejercicio D-10
    sql_drop = "DROP TABLE IF EXISTS reuniones"
    cursor.execute(sql_drop)
    print("---LIMPIEZA FINAL---")
    print("Tabla 'reuniones' eliminada correctamente.")

    sql_del_cliente = "DELETE FROM clientes WHERE nombre_empresa = %s"
    cursor.execute(sql_del_cliente, ("DataSur Consulting",))
    conexion.commit()
    print(f"Cliente 'DataSur Consulting' eliminado | Filas afectadas: {cursor.rowcount}")

    sql_del_dept = "DELETE FROM departamentos WHERE nombre = %s"
    cursor.execute(sql_del_dept, ("Soporte Técnico",))
    conexion.commit()
    print(f"Departamento 'Soporte Técnico' eliminado | Filas afectadas: {cursor.rowcount}")

except Error as e:
  print("Error al consultar la base de datos:", e)

finally:

  if 'conexion' in locals() and conexion.is_connected():
    cursor.close()
    conexion.close()