# amr_navigation_sim

![ROS 2 Humble](https://img.shields.io/badge/ROS_2-Humble-22314E?style=flat-square&logo=ros&logoColor=white)
![Gazebo](https://img.shields.io/badge/Gazebo-Ignition_Fortress-F58220?style=flat-square&logo=gazebo&logoColor=white)
![Nav2](https://img.shields.io/badge/Navigation-Nav2-1E3A8A?style=flat-square)
![SLAM](https://img.shields.io/badge/SLAM-slam__toolbox-0F766E?style=flat-square)

Autonomous navigation, localization, and mapping stack for a simulated differential-drive warehouse Autonomous Mobile Robot (AMR). Built on **ROS 2 Humble**, **Nav2**, **SLAM Toolbox**, and **robot_localization** in **Gazebo Ignition (Fortress)**.

---

## Demo

<!-- Replace the placeholder below with a GIF or screenshot of RViz2 / Gazebo navigation -->
> *Add a 10–15s GIF or screenshot here showing `slam_toolbox` mapping or Nav2 path execution in RViz2.*  
> `![AMR Navigation Demo](docs/demo.gif)`

---

## System Architecture & Features

| Component | Package / Algorithm | Implementation Details |
| :--- | :--- | :--- |
| **Mapping (SLAM)** | `slam_toolbox` (Async) | Generates 2D occupancy grid maps of the warehouse environment in real time. |
| **Sensor Fusion** | `robot_localization` (EKF) | Fuses simulated wheel odometry and IMU data to publish a filtered `odom -> base_link` transform. |
| **Global Planner** | Nav2 (`A*`) | Computes optimal collision-free global paths across the warehouse map. |
| **Local Controller** | Nav2 (`DWA`) | Dynamic Window Approach controller for smooth velocity tracking and dynamic obstacle avoidance. |
| **Behavior Trees** | `nav2_bt_navigator` | Configured with recovery behaviors (`spin`, `backup`, `wait`) for reliable operation in narrow aisles. |
| **Costmaps** | `nav2_costmap_2d` | Tuned inflation radius and custom footprint polygons tailored to differential-drive AMR kinematics. |

---

## Prerequisites

### Companion Package
This navigation stack depends on the robot description, Gazebo world, and sensor bridge provided by the companion repository:
- [`amr_teleop`](https://github.com/dhushyanth01/amr_teleop) *(update this link if you rename the repository)*

### System & ROS 2 Dependencies
- **OS:** Ubuntu 22.04 LTS
- **ROS 2:** Humble Hawksbill
- **Simulator:** Gazebo Ignition (Fortress)

Install the required ROS 2 packages:
```bash
sudo apt update && sudo apt install -y \
  ros-humble-navigation2 \
  ros-humble-nav2-bringup \
  ros-humble-slam-toolbox \
  ros-humble-robot-localization \
  ros-humble-ros-gz
