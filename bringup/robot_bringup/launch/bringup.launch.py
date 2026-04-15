from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    use_sim = True

    nodes = []

    if use_sim:
        nodes.append(Node(package='robot_sim', executable='sim_node'))
    else:
        nodes.append(Node(package='robot_hardware', executable='hardware_node'))

    nodes.append(Node(package='robot_localization', executable='localization_node'))
    nodes.append(Node(package='robot_perception', executable='perception_node'))
    nodes.append(Node(package='obstacle_avoidance', executable='obstacle_avoidance_node'))
    nodes.append(Node(package='robot_control', executable='control_node'))
    nodes.append(Node(package='robot_system', executable='system_node'))

    return LaunchDescription(nodes)
