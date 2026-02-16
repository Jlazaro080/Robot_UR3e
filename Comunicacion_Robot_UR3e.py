"""
Comunicación con Robot UR3e mediante RTDE (Real-Time Data Exchange)
Autor: Sistema de control de robot
Fecha: Febrero 2026
"""

import rtde_control
import rtde_receive
import time
import numpy as np


class UR3eRTDEController:
    """Clase para controlar el robot UR3e mediante RTDE"""
    
    def __init__(self, robot_ip="192.168.1.100"):
        """
        Inicializar conexión RTDE con el robot UR3e
        
        Args:
            robot_ip (str): Dirección IP del robot
        """
        self.robot_ip = robot_ip
        self.rtde_c = None  # Control interface
        self.rtde_r = None  # Receive interface
        self.connected = False
        
    def connect(self):
        """Establecer conexión con el robot"""
        try:
            print(f"Conectando al robot UR3e en {self.robot_ip}...")
            
            # Inicializar interfaces RTDE
            self.rtde_c = rtde_control.RTDEControlInterface(self.robot_ip)
            self.rtde_r = rtde_receive.RTDEReceiveInterface(self.robot_ip)
            
            self.connected = True
            print("✓ Conexión establecida correctamente")
            return True
            
        except Exception as e:
            print(f"✗ Error al conectar: {e}")
            self.connected = False
            return False
    
    def disconnect(self):
        """Desconectar del robot"""
        try:
            if self.rtde_c:
                self.rtde_c.stopScript()
                self.rtde_c.disconnect()
            if self.rtde_r:
                self.rtde_r.disconnect()
            
            self.connected = False
            print("✓ Desconectado del robot")
            
        except Exception as e:
            print(f"✗ Error al desconectar: {e}")
    
    def get_robot_state(self):
        """
        Obtener estado actual del robot
        
        Returns:
            dict: Diccionario con información del robot
        """
        if not self.connected or not self.rtde_r:
            print("✗ No hay conexión con el robot")
            return None
        
        try:
            state = {
                'joint_positions': self.rtde_r.getActualQ(),  # Posiciones articulares [rad]
                'joint_velocities': self.rtde_r.getActualQd(),  # Velocidades articulares [rad/s]
                'tcp_pose': self.rtde_r.getActualTCPPose(),  # Pose TCP [x,y,z,rx,ry,rz]
                'tcp_speed': self.rtde_r.getActualTCPSpeed(),  # Velocidad TCP
                'joint_temperatures': self.rtde_r.getJointTemperatures(),  # Temperaturas
                'robot_mode': self.rtde_r.getRobotMode(),  # Modo del robot
                'safety_mode': self.rtde_r.getSafetyMode(),  # Modo de seguridad
                'digital_inputs': self.rtde_r.getActualDigitalInputBits(),  # Entradas digitales
                'digital_outputs': self.rtde_r.getActualDigitalOutputBits(),  # Salidas digitales
            }
            return state
            
        except Exception as e:
            print(f"✗ Error al leer estado: {e}")
            return None
    
    def print_robot_state(self):
        """Imprimir estado del robot de forma legible"""
        state = self.get_robot_state()
        
        if state:
            print("\n" + "="*60)
            print("ESTADO DEL ROBOT UR3e")
            print("="*60)
            
            print("\nPosiciones Articulares (grados):")
            joints_deg = np.rad2deg(state['joint_positions'])
            for i, angle in enumerate(joints_deg):
                print(f"  Joint {i+1}: {angle:8.2f}°")
            
            print("\nPose TCP (x, y, z en metros, rx, ry, rz en radianes):")
            tcp = state['tcp_pose']
            print(f"  Posición: x={tcp[0]:7.4f}, y={tcp[1]:7.4f}, z={tcp[2]:7.4f}")
            print(f"  Rotación: rx={tcp[3]:7.4f}, ry={tcp[4]:7.4f}, rz={tcp[5]:7.4f}")
            
            print(f"\nModo del Robot: {state['robot_mode']}")
            print(f"Modo de Seguridad: {state['safety_mode']}")
            
            print("="*60 + "\n")
    
    def move_j(self, joint_positions, velocity=1.05, acceleration=1.4, asynchronous=False):
        """
        Mover a posiciones articulares específicas
        
        Args:
            joint_positions (list): Lista de 6 ángulos en radianes
            velocity (float): Velocidad articular [rad/s]
            acceleration (float): Aceleración articular [rad/s^2]
            asynchronous (bool): Si True, no espera a que termine el movimiento
        """
        if not self.connected or not self.rtde_c:
            print("✗ No hay conexión con el robot")
            return False
        
        try:
            print(f"Moviendo a posición articular...")
            self.rtde_c.moveJ(joint_positions, velocity, acceleration, asynchronous)
            
            if not asynchronous:
                print("✓ Movimiento completado")
            return True
            
        except Exception as e:
            print(f"✗ Error en movimiento: {e}")
            return False
    
    def move_l(self, tcp_pose, velocity=0.25, acceleration=1.2, asynchronous=False):
        """
        Mover linealmente a una pose TCP
        
        Args:
            tcp_pose (list): [x, y, z, rx, ry, rz]
            velocity (float): Velocidad TCP [m/s]
            acceleration (float): Aceleración TCP [m/s^2]
            asynchronous (bool): Si True, no espera a que termine el movimiento
        """
        if not self.connected or not self.rtde_c:
            print("✗ No hay conexión con el robot")
            return False
        
        try:
            print(f"Movimiento lineal a pose TCP...")
            self.rtde_c.moveL(tcp_pose, velocity, acceleration, asynchronous)
            
            if not asynchronous:
                print("✓ Movimiento completado")
            return True
            
        except Exception as e:
            print(f"✗ Error en movimiento: {e}")
            return False
    
    def set_digital_output(self, pin, state):
        """
        Configurar salida digital
        
        Args:
            pin (int): Número de pin (0-7)
            state (bool): True para HIGH, False para LOW
        """
        if not self.connected or not self.rtde_c:
            print("✗ No hay conexión con el robot")
            return False
        
        try:
            self.rtde_c.setDigitalOut(pin, state)
            print(f"✓ Salida digital {pin} establecida a {'HIGH' if state else 'LOW'}")
            return True
            
        except Exception as e:
            print(f"✗ Error al configurar salida digital: {e}")
            return False
    
    def stop_robot(self):
        """Detener el movimiento del robot"""
        if not self.connected or not self.rtde_c:
            print("✗ No hay conexión con el robot")
            return False
        
        try:
            self.rtde_c.stopL(2.0)  # Detenerse con aceleración de 2.0 m/s^2
            print("✓ Robot detenido")
            return True
            
        except Exception as e:
            print(f"✗ Error al detener robot: {e}")
            return False


def ejemplo_uso():
    """Ejemplo de uso del controlador RTDE"""
    
    # Crear instancia del controlador
    # IMPORTANTE: Cambiar la IP por la de tu robot
    robot = UR3eRTDEController(robot_ip="192.168.1.100")
    
    # Conectar al robot
    if not robot.connect():
        print("No se pudo establecer conexión. Verifica la IP y la conexión de red.")
        return
    
    try:
        # Leer y mostrar estado del robot
        robot.print_robot_state()
        
        # Obtener posición actual
        current_state = robot.get_robot_state()
        current_joints = current_state['joint_positions']
        
        print("Ejemplo de movimientos:")
        print("1. Movimiento pequeño en joint 1")
        
        # Crear nueva posición (mover joint 1 en 10 grados)
        new_joints = current_joints.copy()
        new_joints[0] += np.deg2rad(10)  # +10 grados en joint 1
        
        # Mover a nueva posición
        robot.move_j(new_joints, velocity=0.5, acceleration=0.5)
        
        time.sleep(1)
        
        # Volver a posición original
        robot.move_j(current_joints, velocity=0.5, acceleration=0.5)
        
        # Ejemplo de salida digital
        print("\n2. Control de salida digital")
        robot.set_digital_output(0, True)
        time.sleep(1)
        robot.set_digital_output(0, False)
        
        # Mostrar estado final
        robot.print_robot_state()
        
    except KeyboardInterrupt:
        print("\nInterrumpido por usuario")
        robot.stop_robot()
        
    finally:
        # Desconectar
        robot.disconnect()


if __name__ == "__main__":
    print("="*60)
    print("CONTROL DE ROBOT UR3e MEDIANTE RTDE")
    print("="*60)
    print("\n⚠ ADVERTENCIA: Este script moverá el robot.")
    print("Asegúrate de que el área esté libre de obstáculos.\n")
    
    respuesta = input("¿Deseas continuar? (s/n): ")
    
    if respuesta.lower() == 's':
        ejemplo_uso()
    else:
        print("Operación cancelada.")
