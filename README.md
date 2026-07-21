# Warehouse Mobile 
## Group Members
Member 1: Tran Duc Viet GitHub: winOpd
Member 2: Kieu Minh Nhut GitHub: kieunhut07
Member 3: Nguyen Anh Kiet GitHub: NguyenAnhKiet-135
## Directory Structure
```text
warehouse_mobile_manipulator/
|-- CMakeLists.txt
|-- package.xml
|-- README.md
|-- launch/
|   `-- bringup_all.launch
|-- urdf/
|   `-- robot.urdf
|-- worlds/
|   `-- warehouse.world
|-- scripts/
|   |-- tf_listener.py
|   `-- safety_monitor.py
|-- src/
|   `-- static_broadcaster.cpp
`-- bag/
    `-- run_data.bag
```[cite: 1]

---
## Installation & Build
   cd ~/catkin_ws/src
   git clone [https://github.com/winOpd/warehouse_mobile_manipulator.git]
   cd ~/catkin_ws/src/warehouse_mobile_manipulator/scripts
   chmod +x tf_listener.py safety_monitor.py
