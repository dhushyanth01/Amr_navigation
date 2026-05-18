import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # 1. Get the path to your saved map
    map_file_path = os.path.join(
        get_package_share_directory('amr'), 
        'config', 
        'my_warehouse_map.yaml' 
    )

    # 2. Get the path to the official Nav2 bringup launch file
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    nav2_launch_path = os.path.join(nav2_bringup_dir, 'launch', 'bringup_launch.py')

    # 3. Include the Nav2 launch file, passing in our map and our CUSTOM params
    start_nav2_cmd = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(nav2_launch_path),
        launch_arguments={
            'map': map_file_path,
            'use_sim_time': 'True',
            
            # --- THIS IS THE FIXED LINE ---
            'params_file': os.path.join(get_package_share_directory('amr'), 'config', 'nav2_params.yaml') 
        }.items()
    )

    return LaunchDescription([
        start_nav2_cmd
    ])