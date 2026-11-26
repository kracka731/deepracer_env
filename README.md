# Project: Guaranteeing Safety of Mobile Robots using Proprioceptive Sensing in Unknown, Dynamic Environments 

## System Requirements & Setup 
This project uses Amazon's DeepRacer robots. As such, it uses Ubuntu 20.04 with ROS2 Foxy and Python3.8. If this is not your operating system, use Docker. 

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
- ```$ cd dev_ws/```
- ```$ source install/setup.bash```
- ```$ ros2 launch bcbf nav_sim_demo.launch.py ```

Open a new terminal. Access Docker container via: 
```$ docker compose exec ros2 /bin/bash``` 
```$ cd dev_ws/```
```$ source install/setup.bash```
```$ rviz2 --ros-args -p use_sim_time:=true```
Within rviz, open the nav2_default_view.rviz file

cd deepracer_ws/
.  /usr/share/gazebo-11/setup.sh 
ros2 launch deepracer_bringup nav_amcl_demo_sim.launch.py 
