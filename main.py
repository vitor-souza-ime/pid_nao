from naoqi import ALProxy
import time
import math

# Parâmetros do PID
Kp = 0.5  
Ki = 0.2  
Kd = 0.05 

# Variáveis do PID
integral = 0.0
previous_error = 0.0
dt = 0.1        
epsilon = 0.1 

def connect_to_robot(ip, port=9559):
    motion = ALProxy("ALMotion", ip, port)
    motion.wakeUp()  
    return motion

def get_current_angle(motion, joint_name):
    return motion.getAngles(joint_name, True)[0]

def move_joint_to_angle(motion, joint_name, target_angle):
    motion.setStiffnesses(joint_name, 1.0)
    motion.angleInterpolation(joint_name, target_angle, 1.0, True)

def pid_controller(setpoint, current_angle):
    global integral, previous_error

    error = setpoint - current_angle
    integral += error * dt
    derivative = (error - previous_error) / dt

    # Cálculo do comando PID
    output = Kp * error + Ki * integral + Kd * derivative
    previous_error = error

    return output, error  # Retorna também o erro

def main(robot_ip):
    motion = connect_to_robot(robot_ip)
    joint_name = "LShoulderPitch"  # Articulação a controlar
    setpoint = 1.0  # Ângulo alvo em radianos

    while True:
        current_angle = get_current_angle(motion, joint_name)
        
        # Calcular a saída do PID e o erro
        pid_output, error = pid_controller(setpoint, current_angle)

        # Imprimir o erro
        print("Ângulo atual: {:.2f} rad, Erro: {:.4f} rad".format(current_angle, error))

        # Mover a articulação para o novo ângulo
        move_joint_to_angle(motion, joint_name, current_angle + pid_output)

        # Verificar se o erro é menor que epsilon
        if abs(error) < epsilon:
            print("Alvo atingido com erro menor que epsilon!")
            break

        time.sleep(dt)

    #motion.rest()  # Desativa os motores

if __name__ == "__main__":
    robot_ip = "10.0.1.101"  
    main(robot_ip)
