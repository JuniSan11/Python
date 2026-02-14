"""Validación de acceso:
Solicita usuario, contraseña y rol (admin, editor, visitante). Verifica si las credenciales
son válidas y muestra los permisos disponibles según el rol. Usa múltiples condicionales
y lógica anidada."""
usuario = "junior05"
contraseña = 12345


usuario = input("Ingrese su usuario: ")
contraseña = int(input("Ingrese su contraseña: "))  
rol = input("Ingrese su rol (admin, editor, visitante): ").lower()
if usuario == "junior05" and contraseña == 12345:
    if rol == "admin":
        print("Bienvenido admin.")
    elif rol == "editor":
        print("Bienvenido editor.")
    elif rol == "visitante":
        print("Bienvenido visitante.")
    else:
        print("Rol no reconocido. Acceso limitado.")
else:
    print("Credenciales incorrectas. Acceso denegado.")