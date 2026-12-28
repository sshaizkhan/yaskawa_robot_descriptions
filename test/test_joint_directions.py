"""Check that every joint turns the way the robot controller counts it.

On Yaskawa arms joint 2 (L) counts positive as the arm leans forward, joint 3 (U) as the
forearm rises and joint 5 (B) as the tool rises. On arms with seven joints these are
joints 2, 4 and 6. With a joint the wrong way round, limits and joint states are mirrored.

The Robot Description Setup Assistant runs this, and has the module "models":
tools/robot_check/check.sh in that repository.
"""
from models import every_model, joint_axes


@every_model
def test_joint_directions(model, args):
    axes, tool = joint_axes(model, args)
    lift = {6: ["joint_3", "joint_5"], 7: ["joint_4", "joint_6"]}[len(axes)]
    assert axes["joint_1"][2] > 0.99, "joint_1 must turn about the vertical, upwards"
    assert axes["joint_2"][1] > 0.99, "joint_2 must lean the arm forward"
    for name in lift:
        assert axes[name][1] < -0.99, f"{name} must raise the arm"
    last = f"joint_{len(axes)}"
    assert axes[last] @ tool[:3, 2] < -0.99, f"{last} must turn against tool0's z axis"
