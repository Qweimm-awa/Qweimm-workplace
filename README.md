# Qweimm-workplace

## 空地协同仿真和 A*

- [Gazebo 空地协同仿真](air-ground-sim/README.md) 包含四轮麦克纳姆小车、LoRa、ToF、IMU、两个仓库地图和 Autoware Hybrid A*。
- [A* 网格演示](examples/astar/README.md) 可以在浏览器逐步查看规划过程。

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

[其他地图、话题驾驶、ToF 停车、调速和 LoRa 测试](air-ground-sim/README.md#其他启动命令) · [首次安装和编译](air-ground-sim/README.md#首次安装和编译)
