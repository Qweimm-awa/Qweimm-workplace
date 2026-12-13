# ROS 2 Humble / Gazebo Fortress 空地协同仿真

## warehouse_2 快速启动

在 WSL Ubuntu 22.04 的 Bash 终端里选一段完整复制。以下命令适用于已编译的 `~/air_ground_sim_ws`。如果在克隆的仓库中编译，请把第一行换成进入 `Qweimm-workplace/air-ground-sim` 的命令。切换模式前，在启动终端按 `Ctrl+C` 结束当前仿真。

### WASD 键盘遥控

```bash
cd ~/air_ground_sim_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch air_ground_sim demo.launch.py scenario:=keyboard scene:=warehouse_2
```

点击「麦轮遥控 · WASD」窗口。按住 `W/S` 前进或后退，`A/D` 横移，`Q/E` 旋转，`W+D` 向右前方斜移。松开全部方向键或切换窗口会停车。按空格刹车后，重新按方向键才能继续行驶。

### 自动绕障

```bash
cd ~/air_ground_sim_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 launch air_ground_sim demo.launch.py scene:=warehouse_2
```

小车从 `(-4.0, -1.0)` 出发，用 Autoware Hybrid A* 规划绕过货架的路线，到达 `(3.6, -1.0)` 附近后停车，通过 LoRa 回传 `arrived`。坐标单位为米。

## 其他启动命令

每个新终端先加载一次环境。如果刚用 `Ctrl+C` 结束了仿真，在同一终端可直接选下一条启动命令。

```bash
cd ~/air_ground_sim_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

### 按地图和模式选择

每次运行表中的一条命令。`compact` 是默认小场景，`warehouse` 和 `warehouse_2` 是两张仓库地图。

| 地图 | 模式 | 启动命令 |
| --- | --- | --- |
| `compact` | 默认网格 A* 自动绕障 | `ros2 launch air_ground_sim demo.launch.py` |
| `compact` | Hybrid A* 自动绕障 | `ros2 launch air_ground_sim demo.launch.py scene:=compact planner:=autoware` |
| `compact` | 键盘遥控 | `ros2 launch air_ground_sim demo.launch.py scenario:=keyboard` |
| `compact` | 话题控制 | `ros2 launch air_ground_sim demo.launch.py scenario:=manual` |
| `compact` | 直行至 ToF 触发停车 | `ros2 launch air_ground_sim demo.launch.py scenario:=stop` |
| `warehouse` | Hybrid A* 自动绕障 | `ros2 launch air_ground_sim demo.launch.py scene:=warehouse` |
| `warehouse` | 键盘遥控 | `ros2 launch air_ground_sim demo.launch.py scenario:=keyboard scene:=warehouse` |
| `warehouse` | 话题控制 | `ros2 launch air_ground_sim demo.launch.py scenario:=manual scene:=warehouse` |
| `warehouse` | 直行至 ToF 触发停车 | `ros2 launch air_ground_sim demo.launch.py scenario:=stop scene:=warehouse` |
| `warehouse_2` | Hybrid A* 自动绕障 | `ros2 launch air_ground_sim demo.launch.py scene:=warehouse_2` |
| `warehouse_2` | 键盘遥控 | `ros2 launch air_ground_sim demo.launch.py scenario:=keyboard scene:=warehouse_2` |
| `warehouse_2` | 话题控制 | `ros2 launch air_ground_sim demo.launch.py scenario:=manual scene:=warehouse_2` |
| `warehouse_2` | 直行至 ToF 触发停车 | `ros2 launch air_ground_sim demo.launch.py scenario:=stop scene:=warehouse_2` |

`scenario:=avoid` 是默认模式。`planner:=auto` 在小场景选择 `grid`，在两张仓库地图选择 `autoware`。仓库自动绕障仅支持 Hybrid A*。键盘和话题控制模式下，ToF 继续测距，驾驶者负责避障。

### 调速、无界面运行和数传测试

| 用途 | 启动命令 |
| --- | --- |
| 第二张仓库地图，键盘速度 0.60 m/s | `ros2 launch air_ground_sim demo.launch.py scenario:=keyboard scene:=warehouse_2 rover_speed_mps:=0.60` |
| 第二张仓库地图，自动绕障速度 0.50 m/s | `ros2 launch air_ground_sim demo.launch.py scene:=warehouse_2 rover_speed_mps:=0.50` |
| 小场景无界面绕障 | `ros2 launch air_ground_sim demo.launch.py gui:=false` |
| 第一张仓库地图，无界面绕障 | `ros2 launch air_ground_sim demo.launch.py scene:=warehouse gui:=false rover_speed_mps:=0.50` |
| 第二张仓库地图，无界面绕障 | `ros2 launch air_ground_sim demo.launch.py scene:=warehouse_2 gui:=false` |
| 将前向 ToF 停车阈值设为 0.40 m | `ros2 launch air_ground_sim demo.launch.py scenario:=stop stop_distance_m:=0.40` |
| 测试 LoRa 延迟、比特率和 10% 丢包 | `ros2 launch air_ground_sim demo.launch.py rover_speed_mps:=0.45 lora_delay_ms:=150.0 lora_bitrate_bps:=4800 lora_packet_loss:=0.10` |
| 模拟 LoRa 全部丢包 | `ros2 launch air_ground_sim demo.launch.py lora_packet_loss:=1.0` |

`rover_speed_mps` 默认 0.35 m/s，最高 0.60 m/s。键盘斜移与直行的合速度相同。关闭遥控窗口会结束本次仿真。`gui:=false` 关闭 Gazebo 界面，键盘遥控仍需要图形环境显示面板。

用以下命令查看所有启动参数和默认值。

```bash
ros2 launch air_ground_sim demo.launch.py --show-args
```

### 等待指令再出发

在已加载环境的终端 1 启动小场景，等待任务指令。

```bash
ros2 launch air_ground_sim demo.launch.py auto_start:=false
```

在终端 2 发送开始指令。将 `true` 换成 `false` 可以暂停任务。

```bash
source /opt/ros/humble/setup.bash
ros2 topic pub --once /air/mission/enable std_msgs/msg/Bool '{data: true}'
```

### 通过 ROS 2 话题驾驶

终端 1 从上表选择 `scenario:=manual` 启动。终端 2 执行下面的命令让小车向左横移。`linear.x` 控制前后，`linear.y` 控制左右，`angular.z` 控制旋转。车辆会持续执行最后一条速度指令。

```bash
source /opt/ros/humble/setup.bash
ros2 topic pub --once /ground/cmd_vel geometry_msgs/msg/Twist '{linear: {y: 0.20}}'
```

在终端 2 单独发送零速度指令停车。

```bash
ros2 topic pub --once /ground/cmd_vel geometry_msgs/msg/Twist '{}'
```

## 首次安装和编译

使用 Ubuntu 22.04 或 WSL 2 Ubuntu 22.04，并先按 [ROS 2 Humble 安装文档](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) 安装 ROS 2。WSL 下用 WSLg 显示 Gazebo 界面，也可加 `gui:=false` 无界面运行。

在 Ubuntu 终端运行下面的命令。已克隆仓库的读者可直接进入仓库下的 `air-ground-sim` 目录编译。

```bash
sudo apt update
sudo apt install --no-install-recommends ignition-fortress ros-humble-ros-gz-bridge \
  python3-colcon-common-extensions python3-pil python3-yaml python3-pyqt5

git clone https://github.com/Qweimm-awa/Qweimm-workplace.git
cd Qweimm-workplace/air-ground-sim
source /opt/ros/humble/setup.bash
colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release
source install/setup.bash
```

在仓库中编译后，可留在 `air-ground-sim` 目录直接运行上表中的启动命令。

## 仿真场景

银灰色小车使用四只麦克纳姆轮，每只轮有 8 个斜向滚子的外观。Gazebo Fortress 的 `MecanumDrive` 系统把车身速度转换为四轮转速，球形接触面用定向摩擦近似滚子抓地。车辆可前后走、横移和原地转向。自动绕障仍沿用现有的路径跟踪策略。

黄色无人机在约 1.55 m 高度横向巡航，每 0.5 s 通过模拟 LoRa 刷新目标点和行驶速度。小车默认以最高 0.35 m/s 行驶，绕过挡墙，到绿色标记处停车，并回传状态、测距和姿态角。

## warehouse 仓库

仓库使用 `src/air_ground_sim/maps/warehouse` 中的原始 `map.yaml`、`map.pgm` 和配套 `warehouse.world`。占据图为 350 × 200 格，每格 0.05 m，地图原点为 (-1.50, -5.00) m。启动时将原仓库的静态模型载入 Gazebo Fortress 场景，并加载占据图供规划器使用。

示例任务从 (0.90, 0.00) m 出发，前往 (10.00, -2.30) m。起点离开了原出生位置附近的后墙占据区，终点设在中央货架另一侧的通道。原差速车在默认车速上限 0.35 m/s 下的有界面实跑行驶约 9.39 m，停在距目标约 0.10 m 处。小车通过 LoRa 回传 `arrived` 和 IMU 姿态角。

`air_ground_autoware` 把本地 Autoware.AI 1.12.0 (ROS 1) 的 C++ `astar_search` 移植到 ROS 2 Humble。Hybrid A* 在每个搜索状态中考虑位置、车头方向和矩形车体，本示例只生成前进路径。它读取 `/ground/map`，通过 `/ground/autoware/get_plan` 提供路径，由现有小车控制节点跟踪。仓库使用静态栅格图，运行时新增障碍由前向 ToF 触发近障停车。

## warehouse_2 仓库

仿真副本在 `src/air_ground_sim/maps/warehouse_2`。原始 P2 文本地图有 3000 × 3000 格，每格 0.01 m。副本按 Gazebo 保存状态的坐标校正 90°，按 5 × 5 像素块保守合并到 0.05 m 分辨率，并将占据区向外扩 0.15 m。Gazebo 使用 `.world` 中保存的模型位姿，并从本地加载仓库网格和纹理。传送箱保留原来的两处碰撞体，外观使用两个简化方盒。

示例小车从 (-4.0, -1.0) m 出发，绕过中央货架后前往 (3.6, -1.0) m。该场景使用 Autoware Hybrid A* 和前向 ToF 停车逻辑。

仓库网格和纹理取自 [AWS RoboMaker Small Warehouse World](https://github.com/aws-robotics/aws-robomaker-small-warehouse-world/tree/ros2) 的 `ros2` 分支。资产许可证位于 `src/air_ground_sim/maps/warehouse_2/assets/LICENSE`。

## 更换终点和车速

在 [simulation_assets.py](src/air_ground_sim/air_ground_sim/simulation_assets.py) 中修改 `WAREHOUSE_GOAL` 或 `WAREHOUSE_2_GOAL`。坐标格式为 `(X, Y)`，单位是米，当前每个坐标的接受范围为 -10 到 10。选取通道中的空闲位置并为车身留出转弯空间。重启仿真后，导航目标和绿色标记会一起移动。使用 `--symlink-install` 编译时，编辑该 Python 文件无需重编译。

## 原差速车实测轨迹

| 场景 | 规划器 | 行驶距离 | 停车距目标 |
| --- | --- | --- | --- |
| 小场景 | Autoware Hybrid A* | 4.78 m | 0.10 m |
| `warehouse` | Autoware Hybrid A* | 9.39 m | 0.10 m |
| `warehouse_2` | Autoware Hybrid A* | 8.05 m | 0.10 m |

![warehouse_2 规划路径和实际轨迹](docs/images/warehouse_2_autoware_route.png)

[仓库地图轨迹](docs/images/warehouse_autoware_route.png) · [warehouse_2 场景截图](docs/images/warehouse_2_gazebo.png) · [原仓库场景截图](docs/images/warehouse_gazebo.png) · [四轮车截图](docs/images/gazebo_four_wheel_rover.png)

## 小场景绕障逻辑

- 地图直接读取 Gazebo 场景 `src/air_ground_sim/worlds/coordination.sdf` 中 `obstacle_` 开头的轴对齐障碍，以及 `goal_marker` 的位置。移动障碍或目标标记后重启，地图和默认目标随场景更新。
- A* 在 0.15 m 分辨率的网格上规划。障碍向外留出 0.69 m 的车体和测距余量，路线简化后由车辆逐段跟踪。定位读取 Gazebo 仿真位姿。
- 前向 ToF 独立执行近障停车，默认阈值为 0.35 m。新增或移动障碍时，当前版本具有前向急停功能，绕行路线依赖启动时加载的地图。ToF 停更 0.5 s 或 LoRa 指令超时 1.8 s 时，速度指令置零。
- ToF 参考附件中的 VL53L0X，用窄视场 GPU 扫描模拟单点距离，量程 0.03–2.00 m，频率 20 Hz。IMU 设置为 50 Hz，发布四元数、角速度和线加速度，Python 节点另发姿态角。
- LoRa 使用双向共享软件链路，模拟比特率、延时和丢包。无人机使用简化定高速度控制。

## ROS 2 话题

| 话题 | 内容 |
| --- | --- |
| `/ground/map` | 规划栅格地图 |
| `/ground/plan` | 规划路径，`nav_msgs/msg/Path` |
| `/ground/pose` | Gazebo 仿真坐标系下的小车位姿 |
| `/ground/odom` | 麦克纳姆轮里程计 |
| `/ground/cmd_vel` | 车体坐标系下的前后、横移和转向速度指令 |
| `/ground/tof/range` | ToF 距离，米 |
| `/ground/imu/data`、`/ground/imu/rpy_deg` | IMU 原始数据和三个姿态角，姿态角单位为度 |
| `/air/lora/tx` → `/ground/lora/rx` | 目标点和速度指令 |
| `/ground/lora/tx` → `/air/lora/rx` | 运动状态、距离和姿态回传 |
| `/lora/stats` | 链路接收、送达、丢包、拒绝计数 |

```bash
ros2 topic echo /ground/plan --qos-durability transient_local --once
ros2 topic echo /ground/tof/range
ros2 topic echo /air/lora/rx
```

## 复测与重建

在一个已加载环境的 Ubuntu 终端先运行 `ros2 run air_ground_sim check_demo`，再在另一个终端启动仿真。该脚本覆盖小场景的默认网格规划和直行停车。默认自测检查路径、到达位置、IMU、LoRa 双向传输和绕障间距。直行停车模式为自测加 `--scenario stop`。全丢包模式为自测加 `--expect-link-loss`，并为仿真添加 `lora_packet_loss:=1.0`。

原差速车的默认绕障实测行驶约 4.68 m，停稳时距目标中心约 0.10 m。直行停车测试中，到墙约 0.32 m 时停稳。WSLg 下使用 Mesa 软件渲染。
