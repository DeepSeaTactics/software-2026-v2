
# Binding formats:
#   Button:  integer              e.g. 0, 1, 2...
#   Axis:    (axis_num, dir)      e.g. (1, 1) = pushed forward, (1, -1) = pushed backward
#   Hat:     (hat_index, (x, y)) e.g. (0, (0, 1)) = up, (0, (0, -1)) = down
#   Key:     string               e.g. "w", "space", "up"
#
# Each action: [primary, fallback]

Gamepad = {
    "Up":                           4,
    "Down":                         2,
    "Strafe Left":                  (0, (-1, 0)),
    "Strafe Right":                 (0, (1, 0)),
    "Forward":                      (0, (0, 1)),
    "Backward":                     (0, (0, -1)),
    "Yaw Left":                     (2, -1),
    "Yaw Right":                    (2, 1),
    "Pitch Up":                     (1, -1),
    "Pitch Down":                   (1, 1),
    "Roll Left":                    (0, -1),
    "Roll Right":                   (0, 1),
    "Arm Open":                     0,
    "Arm Close":                    10,
    "Take Photo":                   1,
}


Keyboard = {
    "Up":                           ["space", None],
    "Down":                         ["left shift", None],
    "Strafe Left":                  ["a", None],
    "Strafe Right":                 ["d", None],
    "Forward":                      ["w", None],
    "Backward":                     ["s", None],
    "Yaw Left":                     ["r", None],
    "Yaw Right":                    ["t", None],
    "Pitch Up":                     ["u", None],
    "Pitch Down":                   ["i", None],
    "Roll Left":                    ["j", None],
    "Roll Right":                   ["k", None],
    "Arm Open":                     ["f", None],
    "Arm Close":                    ["v", None],
    "Take Photo":                   ["return", None]
}


ACTION_TO_DOF = {
    "Forward":        (0,  1.0),
    "Backward":       (0, -1.0),
    "Strafe Left":    (1,  -1.0),
    "Strafe Right":   (1,   1.0),
    "Up":             (2,  1.0),
    "Down":           (2, -1.0),
    "Roll Left":      (3,  -1.0),
    "Roll Right":     (3,   1.0),
    "Pitch Up":       (4,  1.0),
    "Pitch Down":     (4, -1.0),
    "Yaw Left":       (5,   -1.0),
    "Yaw Right":      (5,    1.0)
}


dof_to_index = {
    "surge": 0,
    "sway": 1,
    "heave": 2,
    "roll": 3,
    "pitch": 4,
    "yaw": 5
}
