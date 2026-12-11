# AWS DeepRacer in Gazebo Simulation

## System Requirements & Setup 
This project uses Amazon's DeepRacer robots. As such, it uses Ubuntu 20.04 with ROS2 Foxy and Python3.8. If this is not your operating system, use Docker. (This repository was tested on a Ubuntu 22.04 device which used Docker as described in the following instructions.)

First, clone this repository with its submodules:
- ```$ git clone --recurse-submodules https://github.com/kracka731/deepracer_env.git```

Using Docker: 
- Install Docker 
- Navigate to the directory of this project
- Execute the following commands. The first time you build, it may take several minutes. 
- ```$ docker compose up -d``` 
- ```$ docker compose exec ros2 /bin/bash``` 
- Use ROS2 within terminals as desired

## Launching the project
Within the Docker container: 
- ```$ . build_deepracer.sh```
- ```$ . build_dev.sh```
- ```$ ros2 launch sample_node amcl_sim_demo.launch.py ```
- Wait for Gazebo, Rviz, and all other nodes to finish launching.
- Within Rviz, set a 2D Pose Estimate at the current location of the robot. After that has processed, set a 2D Nav Goal in the free space. 

Alternatively, run ```$ ros2 launch sample_node slam_sim_demo.launch.py ``` for navigation using the Slam Toolbox.

## Other notes:
- This repository is structured such that ROS2 packages in active development (that need to be rebuilt often) are in the src/ folder.
- build_dev.sh builds packages that are in the src/ folder, but does not add the command to source that workspace to .bashrc
- Want to use some specific Python libraries? There is some code to implement virtual environments in docker/Dockerfile and docker/build_dev.sh. However, it has only had minimal testing.
- `sample_sim_demo.launch.py` and the corresponding `sample_node` are for a sample node that intercepts the /cmd_vel topic and republishes a different command on the same topic. They can be removed without impeding the functionality of the rest of the repository 
