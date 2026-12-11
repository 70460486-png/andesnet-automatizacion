import logging
import socket
import ipaddress
import time

# Configuración del sistema de logs con marca de tiempo y nivel de severidad
logging.basicConfig(
    filename="auditoria.log",
    level=logging.INFO,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Lista de diccionarios con dispositivos de red de AndesNet S.A.C.
dispositivos = [
    {"hostname": "RTR-CORE-01", "ip": "127.0.0.1", "rol": "Router Core", "puerto": 80, "estado_admin": "activo"},
    {"hostname": "SW-DIST-02", "ip": "192.0.2.1", "rol": "Switch Distribución", "puerto": 22, "estado_admin": "activo"},  # Simulará Timeout (IP de prueba RFC 5737)
    {"hostname": "FW-PERIM-01", "ip": "10.10.1.254", "rol": "Firewall", "puerto": 443, "estado_admin": "mantenimiento"},
    {"hostname": "SW-ACC-05", "ip": "999.999.1.1", "rol": "Switch Acceso", "puerto": 22, "estado_admin": "activo"},       # Simulará Dato Inválido
    {"hostname": "AP-PISO2-01", "ip": "10.10.20.15", "rol": "Access Point", "puerto": 8080, "estado_admin": "inactivo"}
]

def auditar_red(lista_dispositivos):
    print("=== INICIANDO AUDITORÍA DE RED - ANDESNET S.A.C. ===\n")
    logging.info("Inicio de auditoría programada de dispositivos.")

    for dev in lista_dispositivos:
        host = dev.get("hostname", "DESCONOCIDO")
        ip = dev.get("ip", "")
        rol = dev.get("rol", "N/A")
        puerto = dev.get("puerto", 0)
        estado_admin = dev.get("estado_admin", "")

        try:
            # 1. Validación de dirección IP (lanza ValueError si es inválida)
            ipaddress.ip_address(ip)

            # 2. Clasificación lógica inicial
            if estado_admin == "inactivo":
                mensaje = f"{host} ({ip} - {rol}): Estado CRÍTICO (Equipo apagado o fuera de servicio)."
                print(f"[CRÍTICO] {mensaje}")
                logging.error(mensaje)
                continue

            elif estado_admin == "mantenimiento":
                mensaje = f"{host} ({ip} - {rol}): Estado ADVERTENCIA (En ventana de mantenimiento)."
                print(f"[ADVERTENCIA] {mensaje}")
                logging.warning(mensaje)
                continue

            # 3. Prueba de conectividad TCP al puerto de gestión (timeout de 2 segundos)
            with socket.create_connection((ip, puerto), timeout=2):
                mensaje = f"{host} ({ip}:{puerto} - {rol}): Estado OPERATIVO."
                print(f"[OPERATIVO] {mensaje}")
                logging.info(mensaje)

        except ValueError:
            error_msg = f"{host}: Dato inválido detectado en la dirección IP ('{ip}')."
            print(f"[ERROR DE DATOS] {error_msg}")
            logging.error(error_msg)

        except socket.timeout:
            error_msg = f"{host} ({ip}:{puerto}): Tiempo de espera agotado (Timeout) al intentar conectar."
            print(f"[TIMEOUT] {error_msg}")
            logging.error(error_msg)

        except ConnectionRefusedError:
            # Si responde la IP pero el puerto está cerrado, se clasifica como advertencia
            warn_msg = f"{host} ({ip}:{puerto}): Conexión rechazada (Puerto cerrado, host alcanzable)."
            print(f"[ADVERTENCIA] {warn_msg}")
            logging.warning(warn_msg)

        except OSError as e:
            error_msg = f"{host} ({ip}): Error de red inesperado ({e})."
            print(f"[ERROR RED] {error_msg}")
            logging.error(error_msg)

    print("\n=== AUDITORÍA FINALIZADA. Revise 'auditoria.log' ===")
    logging.info("Auditoría finalizada correctamente.")

if __name__ == "__main__":
    auditar_red(dispositivos)# Version 1.1 - Validacion de logs mejorada
