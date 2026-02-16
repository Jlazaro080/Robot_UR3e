"""
Ejemplos Avanzados de Comunicación RTDE con UR3e
"""

from Comunicacion_Robot_UR3e import UR3eRTDEController
import numpy as np
import time


def ejemplo_monitoreo_continuo(robot, duracion=10):
    """
    Monitoreo continuo del estado del robot
    
    Args:
        robot: Instancia del controlador
        duracion: Duración del monitoreo en segundos
    """
    print("\n=== MONITOREO CONTINUO ===")
    print(f"Monitoreando durante {duracion} segundos...")
    
    inicio = time.time()
    
    while (time.time() - inicio) < duracion:
        estado = robot.get_robot_state()
        
        if estado:
            tcp = estado['tcp_pose']
            print(f"\rTCP Position: X={tcp[0]:.3f} Y={tcp[1]:.3f} Z={tcp[2]:.3f}", end="")
        
        time.sleep(0.1)  # Frecuencia de 10 Hz
    
    print("\n✓ Monitoreo completado")


def ejemplo_trayectoria_cuadrada(robot, lado=0.1):
    """
    Dibujar un cuadrado en el plano XY
    
    Args:
        robot: Instancia del controlador
        lado: Longitud del lado del cuadrado en metros
    """
    print("\n=== TRAYECTORIA CUADRADA ===")
    
    # Obtener posición inicial TCP
    estado = robot.get_robot_state()
    pose_inicial = estado['tcp_pose'].copy()
    
    print(f"Dibujando cuadrado de {lado}m de lado...")
    
    # Definir los 4 puntos del cuadrado
    puntos = [
        pose_inicial,  # Punto inicial
        pose_inicial.copy(),
        pose_inicial.copy(),
        pose_inicial.copy(),
        pose_inicial.copy()  # Volver al inicio
    ]
    
    # Modificar posiciones X e Y
    puntos[1][0] += lado  # Derecha
    puntos[2][0] += lado  # Derecha
    puntos[2][1] += lado  # Adelante
    puntos[3][1] += lado  # Adelante
    
    # Ejecutar trayectoria
    velocidad = 0.1  # m/s
    aceleracion = 0.5  # m/s^2
    
    for i, punto in enumerate(puntos[1:], 1):
        print(f"  Moviendo a punto {i}/4...")
        robot.move_l(punto, velocity=velocidad, acceleration=aceleracion)
        time.sleep(0.5)
    
    print("✓ Trayectoria completada")


def ejemplo_trayectoria_circular(robot, radio=0.05, puntos=8):
    """
    Dibujar un círculo en el plano XY
    
    Args:
        robot: Instancia del controlador
        radio: Radio del círculo en metros
        puntos: Número de puntos de la trayectoria
    """
    print("\n=== TRAYECTORIA CIRCULAR ===")
    
    # Obtener posición inicial TCP
    estado = robot.get_robot_state()
    centro = estado['tcp_pose'].copy()
    
    print(f"Dibujando círculo de radio {radio}m con {puntos} puntos...")
    
    # Generar puntos del círculo
    angulos = np.linspace(0, 2*np.pi, puntos+1)
    
    velocidad = 0.08  # m/s
    aceleracion = 0.5  # m/s^2
    
    for i, angulo in enumerate(angulos[1:], 1):
        pose = centro.copy()
        pose[0] += radio * np.cos(angulo)  # X
        pose[1] += radio * np.sin(angulo)  # Y
        
        print(f"  Punto {i}/{puntos} (ángulo: {np.rad2deg(angulo):.0f}°)")
        robot.move_l(pose, velocity=velocidad, acceleration=aceleracion)
        time.sleep(0.3)
    
    print("✓ Trayectoria completada")


def ejemplo_secuencia_pick_place(robot):
    """
    Secuencia simple de pick and place
    """
    print("\n=== SECUENCIA PICK AND PLACE ===")
    
    estado_actual = robot.get_robot_state()
    pose_home = estado_actual['tcp_pose'].copy()
    
    # Definir posiciones
    z_seguridad = 0.3  # Altura de seguridad
    z_agarre = 0.15    # Altura de agarre
    
    # Posición de recogida
    pose_pick = pose_home.copy()
    pose_pick[0] = 0.3
    pose_pick[1] = 0.2
    
    # Posición de colocación
    pose_place = pose_home.copy()
    pose_place[0] = 0.3
    pose_place[1] = -0.2
    
    print("1. Mover a posición segura sobre punto de recogida")
    pose_pick_segura = pose_pick.copy()
    pose_pick_segura[2] = z_seguridad
    robot.move_l(pose_pick_segura, velocity=0.15, acceleration=0.5)
    
    print("2. Descender a posición de agarre")
    pose_pick[2] = z_agarre
    robot.move_l(pose_pick, velocity=0.05, acceleration=0.3)
    
    print("3. Activar gripper (simulado con salida digital)")
    robot.set_digital_output(0, True)
    time.sleep(1)
    
    print("4. Ascender con objeto")
    robot.move_l(pose_pick_segura, velocity=0.05, acceleration=0.3)
    
    print("5. Mover a posición segura sobre punto de colocación")
    pose_place_segura = pose_place.copy()
    pose_place_segura[2] = z_seguridad
    robot.move_l(pose_place_segura, velocity=0.15, acceleration=0.5)
    
    print("6. Descender a posición de colocación")
    pose_place[2] = z_agarre
    robot.move_l(pose_place, velocity=0.05, acceleration=0.3)
    
    print("7. Desactivar gripper")
    robot.set_digital_output(0, False)
    time.sleep(1)
    
    print("8. Ascender")
    robot.move_l(pose_place_segura, velocity=0.05, acceleration=0.3)
    
    print("9. Volver a home")
    robot.move_l(pose_home, velocity=0.15, acceleration=0.5)
    
    print("✓ Secuencia pick and place completada")


def ejemplo_lectura_sensores(robot, duracion=5):
    """
    Lectura continua de sensores y entradas
    
    Args:
        robot: Instancia del controlador
        duracion: Duración de lectura en segundos
    """
    print("\n=== LECTURA DE SENSORES ===")
    print(f"Leyendo sensores durante {duracion} segundos...\n")
    
    inicio = time.time()
    
    while (time.time() - inicio) < duracion:
        estado = robot.get_robot_state()
        
        if estado:
            # Mostrar temperaturas
            temps = estado['joint_temperatures']
            temp_max = max(temps)
            
            # Mostrar entradas digitales
            entradas = estado['digital_inputs']
            
            print(f"\rTemp Max: {temp_max:.1f}°C | Entradas: {bin(entradas)} | "
                  f"Modo: {estado['robot_mode']}", end="")
        
        time.sleep(0.5)
    
    print("\n✓ Lectura completada")


def ejemplo_movimiento_relativo(robot, dx=0, dy=0, dz=0.05):
    """
    Movimiento relativo desde la posición actual
    
    Args:
        robot: Instancia del controlador
        dx, dy, dz: Desplazamientos en metros
    """
    print("\n=== MOVIMIENTO RELATIVO ===")
    
    estado = robot.get_robot_state()
    pose_actual = estado['tcp_pose'].copy()
    
    print(f"Posición actual: X={pose_actual[0]:.3f}, Y={pose_actual[1]:.3f}, Z={pose_actual[2]:.3f}")
    print(f"Aplicando desplazamiento: dX={dx:.3f}, dY={dy:.3f}, dZ={dz:.3f}")
    
    # Calcular nueva pose
    pose_nueva = pose_actual.copy()
    pose_nueva[0] += dx
    pose_nueva[1] += dy
    pose_nueva[2] += dz
    
    # Mover
    robot.move_l(pose_nueva, velocity=0.1, acceleration=0.5)
    
    print("✓ Movimiento relativo completado")
    
    # Volver a posición original
    time.sleep(1)
    robot.move_l(pose_actual, velocity=0.1, acceleration=0.5)


def menu_ejemplos():
    """Menú interactivo para ejecutar ejemplos"""
    
    print("\n" + "="*60)
    print("EJEMPLOS AVANZADOS - ROBOT UR3e")
    print("="*60)
    
    # Conectar al robot
    ip_robot = input("\nIntroduce la IP del robot (Enter para 192.168.1.100): ")
    if not ip_robot:
        ip_robot = "192.168.1.100"
    
    robot = UR3eRTDEController(robot_ip=ip_robot)
    
    if not robot.connect():
        print("No se pudo conectar al robot. Verifica la configuración.")
        return
    
    try:
        while True:
            print("\n" + "-"*60)
            print("EJEMPLOS DISPONIBLES:")
            print("-"*60)
            print("1. Monitoreo continuo del robot")
            print("2. Trayectoria cuadrada")
            print("3. Trayectoria circular")
            print("4. Secuencia pick and place")
            print("5. Lectura de sensores")
            print("6. Movimiento relativo")
            print("7. Ver estado del robot")
            print("0. Salir")
            print("-"*60)
            
            opcion = input("\nSelecciona una opción: ")
            
            if opcion == '1':
                ejemplo_monitoreo_continuo(robot, duracion=10)
            elif opcion == '2':
                ejemplo_trayectoria_cuadrada(robot, lado=0.1)
            elif opcion == '3':
                ejemplo_trayectoria_circular(robot, radio=0.05, puntos=8)
            elif opcion == '4':
                confirmacion = input("⚠ Este ejemplo moverá el robot. ¿Continuar? (s/n): ")
                if confirmacion.lower() == 's':
                    ejemplo_secuencia_pick_place(robot)
            elif opcion == '5':
                ejemplo_lectura_sensores(robot, duracion=5)
            elif opcion == '6':
                ejemplo_movimiento_relativo(robot, dz=0.05)
            elif opcion == '7':
                robot.print_robot_state()
            elif opcion == '0':
                print("\nSaliendo...")
                break
            else:
                print("✗ Opción no válida")
    
    except KeyboardInterrupt:
        print("\n\nInterrumpido por usuario")
        robot.stop_robot()
    
    finally:
        robot.disconnect()
        print("\nPrograma finalizado")


if __name__ == "__main__":
    menu_ejemplos()
