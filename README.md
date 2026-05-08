# Map navigation

This project uses a pre-saved map in GVIZ and sends the robot to five different points on the map.



## Running Tests

After closing all terminals, start ROS master with the following command:

```bash
  roscore
```

Open a new terminal:
```bash
  roslaunch turtlebot3_gazebo turtlebot3_world.launch
```
Open the saved map in another terminal:
```bash
  roslaunch turtlebot3_navigation turtlebot3_navigation.launch map_file:=$HOME/maps/lab_map.yaml
```

To run the autonomous navigation script, open a new terminal:
```bash
  source ~/catkin_ws/devel/setup.bash
  rosrun my_navigation send_goals.py
```
