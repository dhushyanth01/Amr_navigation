# amr_navigation_sim

![ROS 2 Humble](https://img.shields.io/badge/ROS_2-Humble-22314E?style=flat-square&logo=ros&logoColor=white)
![Gazebo](https://img.shields.io/badge/Gazebo-Ignition_Fortress-F58220?style=flat-square&logo=gazebo&logoColor=white)
![Nav2](https://img.shields.io/badge/Navigation-Nav2-1E3A8A?style=flat-square)
![SLAM](https://img.shields.io/badge/SLAM-slam__toolbox-0F766E?style=flat-square)

Autonomous navigation, localization, and mapping stack for a simulated differential-drive warehouse Autonomous Mobile Robot (AMR). Built on **ROS 2 Humble**, **Nav2**, **SLAM Toolbox**, and **robot_localization** in **Gazebo Ignition (Fortress)**.

---

## Project Aim

The goal of this project is to design, integrate, and validate a complete **end-to-end autonomous navigation stack** for an indoor warehouse AMR from scratch in simulation. Specifically, the project aims to:

1. **Fuse multi-sensor data** (wheel odometry + IMU) to produce a smooth, low-drift `odom -> base_link` state estimate.
2. **Map an unknown warehouse environment** with narrow shelving aisles in real time using 2D LiDAR SLAM.
3. **Localize the robot reliably** against the saved static map using Adaptive Monte Carlo Localization (AMCL).
4. **Navigate autonomously** between arbitrary 2D goal poses while avoiding static obstacles and maintaining safe clearance inside tight warehouse corridors.

---

## Outcome & Results

**Result: Successfully Achieved.**

The robot completed the full SLAM-to-navigation pipeline in the simulated warehouse environment:
- **Mapping:** Generated a clean, loop-closed 2D occupancy grid (`200 × 237` cells at `0.05 m/pixel` resolution) accurately capturing all perimeter walls, two central shelving racks, and corner obstacles.
- **Localization:** Established a stable `map -> odom -> base_link` TF tree via AMCL, with live `/scan` LiDAR points staying tightly aligned to map boundaries during motion and turns.
- **Autonomous Navigation:** Computed collision-free global paths and executed smooth aisle-to-aisle navigation using tuned global/local costmaps (`nav2_costmap_2d`) and recovery behaviors without colliding with shelving racks.

---

## System Architecture & Features

| Component | Package / Algorithm | Implementation Details |
| :--- | :--- | :--- |
| **Sensor Fusion** | `robot_localization` (EKF) | Fuses simulated wheel odometry and IMU data (`/imu`) to publish a filtered `odom -> base_link` transform. |
| **Mapping (SLAM)** | `slam_toolbox` (Online Async) | Builds a 2D occupancy grid map (`/map`) of the warehouse in real time from `/scan` and filtered odometry. |
| **Map Serving** | `nav2_map_server` | Loads and serves the saved static warehouse map (`my_warehouse_map.yaml` / `.pgm`) with `TRANSIENT_LOCAL` QoS. |
| **Localization** | `nav2_amcl` | Particle-filter localization estimating the `map -> odom` transform by matching live 2D LiDAR scans against the static map. |
| **Global Planner** | Nav2 (`A*` / NavFn) | Computes optimal collision-free global paths across the warehouse costmap. |
| **Local Controller** | Nav2 (`DWA` / DWB) | Dynamic Window Approach controller for smooth differential-drive velocity tracking and obstacle avoidance. |
| **Behavior Trees** | `nav2_bt_navigator` | Manages navigation state transitions and recovery behaviors (`spin`, `backup`, `wait`) in tight aisles. |
| **Costmaps** | `nav2_costmap_2d` | Tuned obstacle and inflation layers tailored to the differential-drive AMR footprint and aisle clearance. |

---

## How We Built It (Technical Pipeline)

1. **Simulation & Sensor Bringup (`basic_launch.py`)**
   - Spawned the differential-drive AMR in Gazebo Ignition Fortress using the robot description and sensor bridges from `amr_teleop`.
   - Configured `robot_localization` (`ekf.yaml`) to fuse wheel odometry with `/imu` orientation and angular velocity, reducing heading drift during turns.

2. **Warehouse Mapping via Online Async SLAM**
   - Launched `slam_toolbox` in asynchronous mode and teleoperated the robot manually through every warehouse aisle.
   - Verified TF alignment (`map -> odom -> base_link`) and live `/scan` overlay in RViz2, then serialized the finished map to `config/my_warehouse_map.yaml` and `config/my_warehouse_map.pgm`.

3. **Autonomous Navigation & Parameter Tuning (`navigation.launch.py`)**
   - Integrated `nav2_bringup` with custom parameters (`config/nav2_params.yaml`) and `use_sim_time: True`.
   - Tuned the robot footprint, obstacle inflation radius, and planner tolerances so the AMR can safely enter, traverse, and turn around narrow shelving corridors without getting stuck in local minima.
   - Initialized AMCL via **2D Pose Estimate** in RViz2 and validated multi-point autonomous navigation using **2D Goal Pose**.

---

## Visual Outputs & Progression

### 1. Real-Time SLAM Mapping (`slam_toolbox`)
During teleoperation, `slam_toolbox` incrementally builds the warehouse occupancy grid from live `/scan` rays while maintaining the `map -> odom -> base_link` TF chain.

| Initial Exploration | Completed Warehouse SLAM Map |
| :---: | :---: |
| ![Early SLAM Mapping](docs/images/slam_initial.png) | ![Completed SLAM Map](docs/images/slam_complete.png) |
| *Live LiDAR scan (`/scan`) and TF tree during early mapping.* | *Full warehouse layout mapped with IMU, RobotModel, and LiDAR aligned.* |

### 2. Saved Static Map (`my_warehouse_map.pgm`)
The finalized occupancy grid exported for `nav2_map_server` (`0.05 m` resolution, `200 × 237` grid, origin at `[-4.96, -5.66, 0.0]`):

![Saved Warehouse Map](docs/images/my_warehouse_map.png)

### 3. Autonomous Navigation & Global Costmap (`Nav2` + `AMCL`)
With `map_server` and `amcl` active, Nav2 generates inflated costmaps around the shelving racks and walls so the AMR navigates safely through the aisles.

| Localized in Central Aisle | Navigating Around Shelving Corner | Traversing Side Aisle |
| :---: | :---: | :---: |
| ![Central Aisle Localization](docs/images/nav2_central_aisle.jpg) | ![Corner Navigation](docs/images/nav2_corner_turn.jpg) | ![Side Aisle Navigation](docs/images/nav2_side_aisle.jpg) |
| *AMCL localized on `/global_costmap/costmap` with tuned inflation layers.* | *Live `/scan` rays locked to map walls while rounding the bottom aisle.* | *Smooth corridor traversal with clear safety margins on both sides.* |

---

## Prerequisites

### Companion Package
This navigation stack depends on the robot description, Gazebo world, and sensor bridge provided by the companion repository:
- [`amr_teleop`](https://github.com/dhushyanth01/amr_teleop)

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
  ros-humble-ros-gz \
  ros-humble-teleop-twist-keyboard
```

---

## Usage

### 1. Build the Workspace
```bash
cd ~/ros_ws
colcon build
source ~/ros_ws/install/setup.bash
```

### 2. Launch Simulation & EKF Localization
```bash
ros2 launch Amr_navigation basic_launch.py
```

### 3. Launch Nav2 Autonomous Navigation
In a new sourced terminal:
```bash
ros2 launch Amr_navigation navigation.launch.py
```

### 4. Visualize & Send Goals in RViz2
```bash
rviz2 -d $(ros2 pkg prefix nav2_bringup)/share/nav2_bringup/rviz/nav2_default_view.rviz --ros-args -p use_sim_time:=true
```
1. Click **2D Pose Estimate** and set the robot's initial pose on the map to initialize AMCL.
2. Click **2D Goal Pose** anywhere in the warehouse to command the AMR to navigate autonomously.
