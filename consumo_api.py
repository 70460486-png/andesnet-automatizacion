import os
import json
import requests

# Obtener token desde variable de entorno (nunca hardcodeado en el código)
API_TOKEN = os.getenv("ANDESNET_API_TOKEN", "TOKEN_NO_CONFIGURADO")
BASE_URL = "https://httpbin.org"

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

# 1. Método GET: Consultar estado simulado de inventario/headers
resp_get = requests.get(f"{BASE_URL}/get", headers=headers, params={"sede": "Lima-Central", "vlan": "100"})
print(f"Código HTTP GET: {resp_get.status_code}")

# 2. Método POST: Enviar actualización de configuración de interfaz
payload_config = {
    "dispositivo": "RTR-CORE-01",
    "interfaz": "GigabitEthernet0/1",
    "ip": "10.10.100.1/24",
    "vlan": 100,
    "estado": "up"
}
resp_post = requests.post(f"{BASE_URL}/post", headers=headers, json=payload_config)
print(f"Código HTTP POST: {resp_post.status_code}")

# 3. Extracción y transformación limpia de datos JSON
datos_post = resp_post.json()
config_recibida = datos_post.get("json", {})

salida_limpia = {
    "empresa": "AndesNet S.A.C.",
    "codigo_estado_http": resp_post.status_code,
    "autenticacion_validada": "Authorization" in datos_post.get("headers", {}),
    "recurso_configurado": {
        "nombre_equipo": config_recibida.get("dispositivo"),
        "interfaz": config_recibida.get("interfaz"),
        "direccion_ip": config_recibida.get("ip"),
        "vlan_asignada": config_recibida.get("vlan"),
        "estado_operativo": config_recibida.get("estado")
    }
}

with open("resultado_api.json", "w", encoding="utf-8") as f:
    json.dump(salida_limpia, f, indent=4, ensure_ascii=False)

print("Archivo 'resultado_api.json' generado con éxito.")