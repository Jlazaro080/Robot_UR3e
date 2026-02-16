# Comunicación Robot UR3e mediante RTDE

Este proyecto implementa la comunicación con un robot UR3e de Universal Robots utilizando el protocolo RTDE (Real-Time Data Exchange).

## 📋 Requisitos

- Python 3.7 o superior
- Robot UR3e con conexión de red
- Biblioteca ur-rtde
- NumPy

## 🔧 Instalación

1. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

1. **Configurar la IP del robot:**
   - Abre el archivo `Comunicacion_Robot_UR3e.py`
   - Modifica la línea con la IP del robot (por defecto: `192.168.1.100`)
   - Encuentra en la función `ejemplo_uso()`:
   ```python
   robot = UR3eRTDEController(robot_ip="192.168.1.100")  # Cambiar aquí
   ```

2. **Verificar conectividad:**
   - Asegúrate de que tu PC puede hacer ping al robot
   - El robot debe estar encendido y en modo remoto

## 🚀 Uso

### Ejecución básica

```bash
python Comunicacion_Robot_UR3e.py
```

### Uso de la clase en tu código

```python
from Comunicacion_Robot_UR3e import UR3eRTDEController
import numpy as np

# Crear instancia y conectar
robot = UR3eRTDEController(robot_ip="192.168.1.100")
robot.connect()

# Leer estado del robot
estado = robot.get_robot_state()
print(estado['tcp_pose'])

# Mover a posición articular (en radianes)
posiciones = [0, -1.57, 1.57, -1.57, -1.57, 0]
robot.move_j(posiciones, velocity=0.5, acceleration=0.5)

# Movimiento lineal (x, y, z en metros; rx, ry, rz en radianes)
pose_tcp = [0.3, 0.2, 0.4, 0, 3.14, 0]
robot.move_l(pose_tcp, velocity=0.1, acceleration=0.3)

# Controlar salidas digitales
robot.set_digital_output(0, True)  # Activar salida 0

# Desconectar
robot.disconnect()
```

## 📚 Funciones Principales

### Conexión
- `connect()`: Establece conexión RTDE con el robot
- `disconnect()`: Cierra la conexión

### Lectura de Datos
- `get_robot_state()`: Obtiene estado completo del robot
- `print_robot_state()`: Muestra estado en formato legible

### Control de Movimiento
- `move_j(positions, velocity, acceleration)`: Movimiento articular
- `move_l(pose, velocity, acceleration)`: Movimiento lineal TCP
- `stop_robot()`: Detiene el movimiento inmediatamente

### Control de I/O
- `set_digital_output(pin, state)`: Controla salidas digitales

## 📊 Datos Disponibles

El método `get_robot_state()` retorna:
- **joint_positions**: Posiciones articulares [rad]
- **joint_velocities**: Velocidades articulares [rad/s]
- **tcp_pose**: Pose del TCP [x, y, z, rx, ry, rz]
- **tcp_speed**: Velocidad del TCP
- **joint_temperatures**: Temperaturas de las articulaciones
- **robot_mode**: Modo del robot
- **safety_mode**: Modo de seguridad
- **digital_inputs**: Estado de entradas digitales
- **digital_outputs**: Estado de salidas digitales

## ⚠️ Advertencias de Seguridad

- **SIEMPRE** verifica que el área de trabajo esté libre antes de ejecutar movimientos
- Mantén el botón de parada de emergencia accesible
- Comienza con velocidades y aceleraciones bajas
- Verifica los límites del espacio de trabajo del UR3e
- No ejecutes código no probado en producción

## 🔍 Solución de Problemas

### Error de conexión
- Verifica la IP del robot
- Comprueba que el robot esté en modo remoto
- Revisa el firewall de tu PC
- Haz ping al robot: `ping 192.168.1.100`

### El robot no se mueve
- Verifica que el robot no esté en modo de parada de emergencia
- Comprueba que el programa del robot permita control externo
- Revisa los límites de seguridad configurados

### Errores de biblioteca
```bash
pip install --upgrade ur-rtde numpy
```

## 📖 Referencias

- [Documentación ur-rtde](https://sdurobotics.gitlab.io/ur_rtde/)
- [Manual Universal Robots](https://www.universal-robots.com/download/)
- [Protocolo RTDE](https://www.universal-robots.com/articles/ur/interface-communication/real-time-data-exchange-rtde-guide/)

## 📝 Licencia

Este código es para uso educativo y de desarrollo. Úsalo bajo tu propia responsabilidad.
