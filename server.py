import json
from wsgiref.simple_server import make_server

# Nuestra "base de datos" en memoria y un contador para los IDs
tasks = {}
next_id = 1

def app(environ, start_response):
    # 1. Extraemos el verbo HTTP (GET, POST, etc.) y la ruta (/tasks)
    method = environ.get('REQUEST_METHOD')
    path = environ.get('PATH_INFO')
    
    # Imprimimos en la consola para ver qué está llegando
    print(f"Recibimos una petición: {method} a la ruta {path}")
    
    # 2. Preparamos una respuesta por defecto (solo temporalmente)
    status = '200 OK'
    headers = [('Content-Type', 'application/json; charset=utf-8')]
    start_response(status, headers)
    
    # 3. Devolvemos un JSON de prueba
    respuesta_temporal = {"mensaje": "Servidor funcionando, esperando instrucciones"}
    return [json.dumps(respuesta_temporal).encode('utf-8')]

# 4. Encendemos el servidor en el puerto 9292
if __name__ == '__main__':
    port = 9292
    with make_server('', port, app) as httpd:
        print(f"Escuchando en http://localhost:{port}...")
        httpd.serve_forever()