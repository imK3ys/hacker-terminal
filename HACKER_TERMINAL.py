# TERMINAL HACKER

# ---------- LISTAS ----------
ips = ["192.168.1.1", "192.168.1.10", "192.168.1.25", "192.168.1.40"]
nombres = ["router", "pc-oficina", "servidor-web", "camara-entrada"]
claves = ["admin", "oficina1", "web2026", "camara"]
hackeados = []

# ---------- FUNCIONES (las máquinas) ----------

def conectar(ip):
    if ip not in ips:
        print("No se puede conectar: la IP no existe")
        return
    if ip in hackeados:
        print("ya te has conectado a esta ip")
        return
    pos = ips.index(f"{ip}")
    clave = claves[pos]
    for intento in range(1, 4):           # intento vale 1, 2 y 3
        respuesta = input("Contraseña: ")
        if respuesta == clave:
            print(f"Acceso concedido a {nombres[pos]} 🔓")
            hackeados.append(ip)
            return                         # sale de la función: ¡ha entrado!
        elif intento == 1:
            print(f"Incorrecta. Pista: tiene {(len(claves[pos]))} caracteres")
        elif intento == 2:
            print(f"Incorrecta. Pista: empieza por '{clave[0]}'")
    print("Acceso bloqueado. Demasiados intentos.")

def mostrar_ayuda():
    print("Comandos disponibles:")
    print("ayuda - muestra esta lista")
    print("scan - busca equipos en la red")
    print("salir - termina el juego")
    print("ping - comprueba si una IP está activa")
    print("conectar - intenta entrar en un equipo con su contraseña")
    
def scan():
    for i in range(len(ips)):
        print(f"{ips[i]} {nombres[i]}")

def ping(ip):
    if ip in ips:
        print(f"Respuesta desde {ip}: el equipo está activo")
    else:
        print(f"Sin respuesta: {ip} no existe en la red")

# ---------- PROGRAMA PRINCIPAL ----------

print("¡Bienvenido!")

while True:
    comando = input("> ").lower()
    if comando == "salir":
        print("Desconectando... ¡Thats all folks!")
        break
    elif comando == "scan":
        scan()
    elif comando == "ayuda":
        mostrar_ayuda()
    elif comando == "ping":
        pedir_ip = input("IP: ")
        ping(pedir_ip)
    elif comando == "conectar":
        ip = input("IP: ")
        conectar(ip)
        print(f"Equipos hackeados: {len(hackeados)} / {len(ips)}")
        if len(hackeados) == len(ips):
            print("Increible... lo has conseguido, felicidades supongo, nunca he visto a nadie que lo pudiera hacer...")
            input("Pulsa Enter para salir...")
            break
    else:
        print("Comando no existente")
