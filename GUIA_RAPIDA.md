# 🚀 Guía Rápida - Robot UR3e RTDE

## Instalación Rápida
```bash
pip install ur-rtde numpy
```

## 🔌 Conexión Básica
```python
from Comunicacion_Robot_UR3e import UR3eRTDEController

robot = UR3eRTDEController(robot_ip="192.168.1.100")
robot.connect()
```

## 📊 Leer Estado
```python
# Ver todo el estado
robot.print_robot_state()

# Obtener datos específicos
estado = robot.get_robot_state()
tcp_pose = estado['tcp_pose']
joint_pos = estado['joint_positions']
```

## 🎯 Movimientos

### Movimiento Articular (Joint)
```python
import numpy as np

# Posiciones en radianes para las 6 articulaciones
posiciones = [0, -1.57, 1.57, -1.57, -1.57, 0]
robot.move_j(posiciones, velocity=0.5, acceleration=0.5)

# Convertir de grados a radianes
angulos_grados = [0, -90, 90, -90, -90, 0]
angulos_rad = [np.deg2rad(ang) for ang in angulos_grados]
robot.move_j(angulos_rad)
```

### Movimiento Lineal (TCP)
```python
# Pose: [x, y, z (metros), rx, ry, rz (radianes)]
pose = [0.3, 0.2, 0.4, 0, 3.14, 0]
robot.move_l(pose, velocity=0.1, acceleration=0.5)
```

### Movimiento Relativo
```python
# Obtener posición actual
estado = robot.get_robot_state()
pose_actual = estado['tcp_pose'].copy()

# Modificar posición
pose_actual[2] += 0.05  # Subir 5cm en Z
robot.move_l(pose_actual)
```

## 🔌 Control de I/O

### Salidas Digitales
```python
# Activar salida 0 (ej: gripper)
robot.set_digital_output(0, True)

# Desactivar
robot.set_digital_output(0, False)
```

### Leer Entradas Digitales
```python
estado = robot.get_robot_state()
entradas = estado['digital_inputs']
print(f"Entradas digitales: {bin(entradas)}")
```

## ⚠️ Control de Seguridad

### Detener Robot
```python
robot.stop_robot()
```

### Desconexión Segura
```python
try:
    # Tu código aquí
    pass
finally:
    robot.disconnect()
```

## 📏 Conversiones Útiles

### Grados ↔ Radianes
```python
import numpy as np

# Grados a radianes
radianes = np.deg2rad(90)

# Radianes a grados
grados = np.rad2deg(1.57)
```

### Milímetros ↔ Metros
```python
# mm a m
metros = 100 / 1000  # 100mm = 0.1m

# m a mm
milimetros = 0.3 * 1000  # 0.3m = 300mm
```

## 🎨 Ejemplos de Trayectorias

### Cuadrado
```python
poses = []
base = [0.3, 0.2, 0.3, 0, 3.14, 0]
lado = 0.1

# 4 esquinas
for dx, dy in [(0,0), (lado,0), (lado,lado), (0,lado)]:
    pose = base.copy()
    pose[0] += dx
    pose[1] += dy
    robot.move_l(pose, velocity=0.1, acceleration=0.5)
```

### Círculo
```python
import numpy as np

centro = [0.3, 0.0, 0.3, 0, 3.14, 0]
radio = 0.05
puntos = 12

for i in range(puntos + 1):
    angulo = 2 * np.pi * i / puntos
    pose = centro.copy()
    pose[0] += radio * np.cos(angulo)
    pose[1] += radio * np.sin(angulo)
    robot.move_l(pose, velocity=0.08, acceleration=0.5)
```

## 🔍 Diagnóstico

### Verificar Temperatura
```python
estado = robot.get_robot_state()
temps = estado['joint_temperatures']
print(f"Temperatura máxima: {max(temps)}°C")
```

### Ver Modo del Robot
```python
estado = robot.get_robot_state()
print(f"Modo: {estado['robot_mode']}")
print(f"Seguridad: {estado['safety_mode']}")
```

## 💾 Template Completo

```python
from Comunicacion_Robot_UR3e import UR3eRTDEController
import numpy as np
import time

def mi_aplicacion():
    # Conectar
    robot = UR3eRTDEController(robot_ip="192.168.1.100")
    
    if not robot.connect():
        print("Error de conexión")
        return
    
    try:
        # Ver estado inicial
        robot.print_robot_state()
        
        # Tu código aquí
        # ...
        
    except KeyboardInterrupt:
        print("Interrumpido")
        robot.stop_robot()
        
    except Exception as e:
        print(f"Error: {e}")
        robot.stop_robot()
        
    finally:
        robot.disconnect()

if __name__ == "__main__":
    mi_aplicacion()
```

## 📞 Valores Comunes UR3e

- **Alcance máximo**: ~500mm
- **Payload**: hasta 3kg
- **Velocidad TCP típica**: 0.1 - 0.3 m/s
- **Velocidad articular típica**: 0.5 - 1.5 rad/s
- **Puerto RTDE**: 30004

## 🆘 Errores Comunes

| Error | Solución |
|-------|----------|
| "Connection refused" | Verifica IP y que el robot esté en modo remoto |
| "Protective stop" | Revisa límites de seguridad, presiona OK en teach pendant |
| "Robot not ready" | Asegúrate que el robot no esté en E-stop |
| Movimiento no ejecuta | Verifica que velocidad/aceleración sean válidas |

## 📚 Archivos del Proyecto

- `Comunicacion_Robot_UR3e.py` - Clase principal
- `ejemplos_avanzados.py` - Ejemplos interactivos
- `config.py` - Configuración
- `README.md` - Documentación completa
- `GUIA_RAPIDA.md` - Este archivo

---

**⚠️ RECORDATORIO DE SEGURIDAD**: Siempre verifica el área de trabajo antes de ejecutar código.
