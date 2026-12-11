#################################################################################
#   Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.          #
#                                                                               #
#   Licensed under the Apache License, Version 2.0 (the "License").             #
#   You may not use this file except in compliance with the License.            #
#   You may obtain a copy of the License at                                     #
#                                                                               #
#       http://www.apache.org/licenses/LICENSE-2.0                              #
#                                                                               #
#   Unless required by applicable law or agreed to in writing, software         #
#   distributed under the License is distributed on an "AS IS" BASIS,           #
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.    #
#   See the License for the specific language governing permissions and         #
#   limitations under the License.                                              #
#################################################################################

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, GroupAction
from launch.actions import IncludeLaunchDescription
from launch_ros.actions import Node
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory

# demo of deepracer simulation in aws bookstore world with navigation and amcl
def generate_launch_description():
    deepracer_bringup_dir = get_package_share_directory('deepracer_bringup')
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    slam_toolbox_dir = get_package_share_directory('slam_toolbox')
    sample_node_dir = get_package_share_directory('sample_node')
    bookstore_path = get_package_share_directory('aws_robomaker_bookstore_world')
    bookstore_world = os.path.join(bookstore_path, 'worlds', 'bookstore.world')
    nav_params = os.path.join(sample_node_dir, 'config', 'params_nav_sim_demo.yaml')

    world_cfg = LaunchConfiguration('world')
    params_cfg = LaunchConfiguration('params')

    declare_world_arg = DeclareLaunchArgument('world', default_value=bookstore_world, description='SDF world file')
    declare_params_arg = DeclareLaunchArgument('params', default_value=nav_params, description='params file')

    rviz_config = os.path.join(
        get_package_share_directory('deepracer_description'),
        'rviz',
        'nav2_default_view.rviz'
    )
    behavior_tree_xml = os.path.join(
        sample_node_dir,
        'config',
        'nav_behavior_tree.xml'
    )

    include_files = GroupAction([
        # start deepracer simulation
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([deepracer_bringup_dir, '/launch/deepracer_sim.launch.py']),
            launch_arguments = {'world': world_cfg}.items()
        ),
        # start navigation planner and controller
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([sample_node_dir, '/launch/navigation_sim.launch.py']),
            launch_arguments = {'default_bt_xml_filename': behavior_tree_xml,
                                'cmd_vel_remap_topic': '/cmd_vel_opt',
                                'params': params_cfg}.items()
        ),
        # start SLAM in online asynchronous mode
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource([slam_toolbox_dir, '/launch/online_async_launch.py']),
            launch_arguments = {'use_sim_time': 'true', 'params_file': deepracer_bringup_dir + '/config/slam_toolbox.yaml'}.items()
        ),
        # start rviz
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            parameters=[{'use_sim_time': True}],
            arguments=['-d', rviz_config]
        ),
        # Start sample_node 
        Node(
            package='sample_node',
            executable='sample_node',
            name='sample_node',
        ),
    ])

    ld = LaunchDescription()
    ld.add_action(declare_world_arg)
    # ld.add_action(declare_map_arg)
    ld.add_action(declare_params_arg)
    ld.add_action(include_files)

    return ld
