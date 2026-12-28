# Yaskawa Motoman Robot Descriptions

<p align="center">
  <img src="docs/images/gp7.png" width="640" alt="Yaskawa Motoman GP7 shown in RViz">
</p>

<p align="center">
  <a href="https://github.com/sshaizkhan/yaskawa_robot_descriptions/actions/workflows/ci.yml"><img src="https://github.com/sshaizkhan/yaskawa_robot_descriptions/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a>
  <a href="https://docs.ros.org/en/humble/"><img src="https://img.shields.io/badge/ROS_2-Humble_|_Jazzy-blue" alt="ROS 2 Humble and Jazzy"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-BSD--3--Clause_|_Apache--2.0-blue" alt="License: BSD-3-Clause and Apache-2.0"></a>
</p>

**ROS 2 URDF/xacro descriptions of 47 Yaskawa Motoman robots**, with the GP, HC and MH series and the seven-axis SIA arms.
Each has visual and collision meshes and joint limits. A launch file shows them in RViz, with a slider for every joint.

## What you get

- **Open licenses only.** Every model comes from an openly licensed ROS package. [THIRD_PARTY.md](THIRD_PARTY.md) names
  the source, the authors and the license of each one.
- **Two files per robot.** A complete URDF to look at, and a macro to put the robot into your own cell.
- **One convention for all models.** Links and joints are numbered from the base (`joint_1`, `joint_2`, ...), tools go on
  `tool0`, and a prefix keeps several robots apart.
- **Meshes that stay small.** Simplified and stored compressed: about 43 MB to download, 143 MB on disk.
- **Checked models.** [CI](.github/workflows/ci.yml) tests every model: the links form one tree, the meshes are complete,
  the collision meshes fit the visual ones, and the main joints turn in the [directions below](#joint-directions).

## Quick start

You need [ROS 2 Humble](https://docs.ros.org/en/humble/Installation.html) or
[Jazzy](https://docs.ros.org/en/jazzy/Installation.html), git and gzip.

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/sshaizkhan/yaskawa_robot_descriptions.git
(cd yaskawa_robot_descriptions && scripts/setup-git-filters.sh)
```

> [!IMPORTANT]
> Do not skip `setup-git-filters.sh`. The visual meshes (`*.dae`) are stored gzip-compressed, and RViz cannot read them
> until this script has registered the `daegz` git filter and unpacked them. Run it once, right after cloning and from
> inside the clone: it checks out all files again, so uncommitted changes are lost.

```bash
cd ~/ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash # humble or jazzy
rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install --packages-select yaskawa_robot_descriptions
source install/setup.bash
ros2 launch yaskawa_robot_descriptions view_robot.launch.py description_file:=gp7.urdf.xacro
```

RViz opens, with a window that has one slider per joint.

| Launch argument | Default | Meaning |
|---|---|---|
| `description_file` | `gp7.urdf.xacro` | Name from the [model list](#models) plus `.urdf.xacro` |
| `prefix` | empty | Prefix for all link and joint names |

## Use a robot in your own xacro

```xml
<xacro:include filename="$(find yaskawa_robot_descriptions)/urdf/gp7_macro.xacro"/>

<link name="world"/>
<xacro:gp7 prefix="left_" parent="world">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:gp7>
```

Attach tools to `<prefix>tool0`, here `left_tool0`. Add `<exec_depend>yaskawa_robot_descriptions</exec_depend>` to your
`package.xml`.

## Joint directions

Joints turn the way the robot controller counts them:

| Six axes | Seven axes (SIA) | Positive direction |
|---|---|---|
| `joint_2` | `joint_2` | Leans the arm forward |
| `joint_3` | `joint_4` | Raises the forearm |
| `joint_5` | `joint_6` | Raises the tool |

## Models

<details>
<summary><b>All 47 models</b></summary>

| Robot | Name | Joints |
|---|---|--:|
| Yaskawa Motoman AR2010 | `ar2010` | 6 |
| Yaskawa Motoman ES165RD II | `es165` | 6 |
| Yaskawa Motoman ES200RD II-120 | `es200_120` | 6 |
| Yaskawa Motoman GP110 | `gp110` | 6 |
| Yaskawa Motoman GP12 | `gp12` | 6 |
| Yaskawa Motoman GP165R | `gp165r` | 6 |
| Yaskawa Motoman GP180 | `gp180` | 6 |
| Yaskawa Motoman GP180-120 | `gp180_120` | 6 |
| Yaskawa Motoman GP200R | `gp200r` | 6 |
| Yaskawa Motoman GP20HL | `gp20hl` | 6 |
| Yaskawa Motoman GP215 | `gp215` | 6 |
| Yaskawa Motoman GP225 | `gp225` | 6 |
| Yaskawa Motoman GP25 | `gp25` | 6 |
| Yaskawa Motoman GP250 | `gp250` | 6 |
| Yaskawa Motoman GP25-12 | `gp25_12` | 6 |
| Yaskawa Motoman GP25-20 | `gp25_20` | 6 |
| Yaskawa Motoman GP35L | `gp35l` | 6 |
| Yaskawa Motoman GP4 | `gp4` | 6 |
| Yaskawa Motoman GP50 | `gp50` | 6 |
| Yaskawa Motoman GP7 | `gp7` | 6 |
| Yaskawa Motoman GP70L | `gp70l` | 6 |
| Yaskawa Motoman GP8 | `gp8` | 6 |
| Yaskawa Motoman GP88 | `gp88` | 6 |
| Yaskawa Motoman GP8L | `gp8l` | 6 |
| Yaskawa Motoman HC10 | `hc10` | 6 |
| Yaskawa Motoman HC10DT | `hc10dt` | 6 |
| Yaskawa Motoman HC10DT-B10 | `hc10dt_b10` | 6 |
| Yaskawa Motoman HC10DTP | `hc10dtp` | 6 |
| Yaskawa Motoman HC20 | `hc20` | 6 |
| Yaskawa Motoman HC20DTP | `hc20dtp` | 6 |
| Yaskawa Motoman HC30PL | `hc30pl` | 6 |
| Yaskawa Motoman MA2010 | `ma2010` | 6 |
| Yaskawa Motoman MH110 | `mh110` | 6 |
| Yaskawa Motoman MH12 | `mh12` | 6 |
| Yaskawa Motoman MH5 | `mh5` | 6 |
| Yaskawa Motoman MH50 | `mh50` | 6 |
| Yaskawa Motoman MH5L | `mh5l` | 6 |
| Yaskawa Motoman MotoMini | `motomini` | 6 |
| Yaskawa Motoman MPX1950 | `mpx1950` | 6 |
| Yaskawa Motoman MS210 | `ms210` | 6 |
| Yaskawa Motoman SIA10D | `sia10d` | 7 |
| Yaskawa Motoman SIA10F | `sia10f` | 7 |
| Yaskawa Motoman SIA20D | `sia20d` | 7 |
| Yaskawa Motoman SIA30D | `sia30d` | 7 |
| Yaskawa Motoman SIA50D | `sia50d` | 7 |
| Yaskawa Motoman SIA5D | `sia5d` | 7 |
| Yaskawa Motoman UP50N-35 | `up50n_35` | 6 |

</details>

## Layout

| Path | Contents |
|---|---|
| `urdf/<model>.urdf.xacro` | Complete robot, fixed to `world` |
| `urdf/<model>_macro.xacro` | Macro to include in another xacro |
| `config/<model>/joint_limits.yaml` | Joint limits in radians and rad/s |
| `meshes/<model>/visual/` | Coloured COLLADA meshes, in millimetres |
| `meshes/<model>/collision/` | Convex STL meshes, in millimetres |
| `launch/`, `rviz/` | Launch file and RViz settings |
| `catalog.yaml`, `images/` | Name, payload, reach and picture of every model, for the [assistant](#related-projects) |
| `LICENSES/` | Texts of the licenses of the models |
| `scripts/` | Git filter setup |
| `test/` | Test of the joint directions |

## Limitations

- **1 models have rods or balancers beside the arm** (`gp225`). They follow
  a joint of the arm through mimic joints, which is close to the real motion but not exact. Leave these joints out of controllers.
- **Collision meshes are convex hulls.** They are a little larger than the links, and close hollows.
- **No inertial data.** The models suit visualization and kinematics, not dynamics simulation.

## Contributing

CI runs the checks of the [Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant)
on every pull request. To run them yourself, build the package, clone the assistant next to it and run from `~/ros2_ws`:

```bash
git clone https://github.com/sshaizkhan/robot-description-setup-assistant.git ~/rdsa
~/rdsa/tools/robot_check/check.sh src/yaskawa_robot_descriptions 50
```

- **A new model needs an open license.** Add its source, authors and license to [THIRD_PARTY.md](THIRD_PARTY.md). Models
  taken from simulation software, or CAD files from the manufacturer without written permission, cannot be accepted.
- Commit meshes only from a clone in which `scripts/setup-git-filters.sh` has run, so that git stores them compressed. Run
  it before you change any file.
- Keep the committed files below 50 MB in total and 5 MB each. Git keeps every version of a mesh, so simplify it before
  the first commit. The check looks at the last commit.
- A new robot also needs a row in the [model list](#models), an entry in `catalog.yaml` and a picture in `images/`.
  The [format of the catalog](https://github.com/sshaizkhan/robot-description-setup-assistant/blob/master/docs/catalog.md)
  is documented in the assistant. A test compares all three with the files.

## Related projects

[Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant) shows these robots in
the browser, in 3D, together with Universal Robots arms and Robotiq grippers. The sibling packages work the same way:

| Package | Models |
|---|--:|
| [ABB](https://github.com/sshaizkhan/abb_robot_descriptions) | 26 |
| [FANUC](https://github.com/sshaizkhan/fanuc_robot_descriptions) | 39 |
| [KUKA](https://github.com/sshaizkhan/kuka_robot_descriptions) | 56 |
| **Yaskawa Motoman** (this one) | 47 |

## License

The models were converted from [ros-industrial/motoman](https://github.com/ros-industrial/motoman)
and keep the license of their source, [Apache License 2.0](LICENSES/Apache-2.0.txt) or [BSD 3-Clause License](LICENSES/BSD-3-Clause.txt). [THIRD_PARTY.md](THIRD_PARTY.md)
lists it for every model, with the authors and the changes made here. This package's own files are under the
[BSD 3-Clause License](LICENSE).

Yaskawa Motoman product names are trademarks of their owner.
This project is not affiliated with or endorsed by Yaskawa Motoman.
