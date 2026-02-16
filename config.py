"""
Archivo de configuración para el robot UR3e
"""

# CONFIGURACIÓN DE RED
ROBOT_IP = "192.168.1.100"  # Cambiar por la IP de tu robot
ROBOT_PORT = 30004  # Puerto RTDE por defecto

# PARÁMETROS DE MOVIMIENTO
DEFAULT_JOINT_VELOCITY = 1.05  # rad/s
DEFAULT_JOINT_ACCELERATION = 1.4  # rad/s^2
DEFAULT_TCP_VELOCITY = 0.25  # m/s
DEFAULT_TCP_ACCELERATION = 1.2  # m/s^2

# VELOCIDADES SEGURAS (más lentas para pruebas)
SAFE_JOINT_VELOCITY = 0.5  # rad/s
SAFE_JOINT_ACCELERATION = 0.5  # rad/s^2
SAFE_TCP_VELOCITY = 0.1  # m/s
SAFE_TCP_ACCELERATION = 0.5  # m/s^2

# LÍMITES DEL ESPACIO DE TRABAJO (UR3e)
# Formato: [min, max] en metros
WORKSPACE_X = [-0.5, 0.5]
WORKSPACE_Y = [-0.5, 0.5]
WORKSPACE_Z = [0.0, 0.7]

# POSICIONES PREDEFINIDAS (en radianes)
# Formato: [joint1, joint2, joint3, joint4, joint5, joint6]
POSITION_HOME = [0, -1.57, 1.57, -1.57, -1.57, 0]
POSITION_REST = [0, -2.0, 2.0, -1.57, -1.57, 0]
POSITION_VERTICAL = [0, -1.57, 0, -1.57, -1.57, 0]

# POSES TCP PREDEFINIDAS
# Formato: [x, y, z, rx, ry, rz] (metros y radianes)
TCP_POSE_HOME = [0.3, 0.0, 0.4, 0, 3.14, 0]
TCP_POSE_SAFE = [0.2, 0.0, 0.5, 0, 3.14, 0]

# CONFIGURACIÓN DE I/O
GRIPPER_OUTPUT_PIN = 0  # Pin de salida para el gripper
SENSOR_INPUT_PIN = 0    # Pin de entrada para sensor

# TIEMPOS (en segundos)
GRIPPER_DELAY = 1.0  # Tiempo de espera después de activar/desactivar gripper
MOVE_DELAY = 0.5     # Tiempo de espera entre movimientos
SAFETY_TIMEOUT = 30.0  # Timeout para operaciones

# CONFIGURACIÓN DE MONITOREO
MONITOR_FREQUENCY = 10  # Hz (frecuencia de lectura de datos)
TEMP_WARNING = 60.0     # °C (temperatura de advertencia)
TEMP_CRITICAL = 70.0    # °C (temperatura crítica)

# CONFIGURACIÓN DE LOGGING
LOG_ENABLED = True
LOG_FILE = "robot_log.txt"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# CONFIGURACIÓN DE SEGURIDAD
ENABLE_SAFETY_CHECKS = True
COLLISION_DETECTION = True
PROTECTIVE_STOP_ENABLED = True

# OFFSETS Y CALIBRACIÓN
TCP_OFFSET = [0, 0, 0, 0, 0, 0]  # Offset del TCP (si se usa herramienta)
BASE_OFFSET = [0, 0, 0, 0, 0, 0]  # Offset de la base

# PESO DE LA CARGA (kg)
PAYLOAD_MASS = 0.5  # Cambiar según herramienta/carga
PAYLOAD_COG = [0, 0, 0.1]  # Centro de gravedad [x, y, z] en metros
