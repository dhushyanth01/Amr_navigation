# amr_navigation_sim

This package contains the autonomous navigation and mapping stack for a simulated warehouse Autonomous Mobile Robot (AMR). It leverages the **ROS 2 Nav2** ecosystem and **SLAM Toolbox** to provide reliable path planning, obstacle avoidance, and environment mapping in Gazebo Ignition.

## 🚀 Key Features
- **Asynchronous SLAM**: Configured using `slam_toolbox` to generate high-resolution occupancy grids of the warehouse environment.
- **Sensor Fusion (EKF)**: Integrates simulated Odometry and IMU data via `robot_localization` to publish a stable `odom` $\rightarrow$ `base_link` transformation.
- **Nav2 Autonomy Stack**: 
  - **Global Planner**: Implementation of $A^*$ for optimal route generation.
  - **Local Controller**: Task-aware DWA (Dynamic Window Approach) for dynamic obstacle avoidance.
  - **Behavior Trees**: Standard recovery behaviors (spin, backup, wait) for robust navigation in narrow warehouse aisles.
- **Custom Costmaps**: Tuned inflation layers and footprint polygons specific to differential-drive AMRs.

## 🛠️ Prerequisites
This autonomy stack requires the physical simulation and sensor bridge provided by the hardware interface repository. 

Please ensure you have cloned and built the companion package:
- [amr_teleop](https://github.com/dhushyanth01/amr_teleop) *(Replace link if your teleop repo name is different)*

**System Requirements:**
- ROS 2 Humble
- Gazebo Ignition (Fortress)
- `nav2_bringup` and `slam_toolbox`

## 🔧 Installation

1. Navigate to your ROS 2 workspace source directory:
   ```bash
   cd ~/ros2_ws/src
