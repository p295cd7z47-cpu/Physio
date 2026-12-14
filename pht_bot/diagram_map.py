"""Where each muscle sits on the evaluation sheet's horse diagrams, so findings can be highlighted.

Positions are percentages of each diagram image's width and height, measured on the practice's
current diagrams (horse_left.jpg, horse_right.jpg, horse_front_rear.jpg). If those images are
replaced with differently framed ones, these positions need re-measuring.

Shapes: ("seg", x1, y1, x2, y2, width) is a band along a muscle; ("ell", cx, cy, rx, ry) is an oval.
Views: "L" left side (horse_left), "R" right side (horse_right), and on horse_front_rear "F" front
(the horse's right is on the viewer's left) and "B" behind (the horse's left is on the viewer's left).
"""

# muscle: {view: {side: [shapes]}}. Lateral views only show their own side.
MUSCLES: dict[str, dict] = {
    "poll (rectus capitis, obliquus capitis)": {
        "L": {"left": [("ell", 14, 9, 3, 4)]},
        "R": {"right": [("ell", 86, 8, 3, 4)]},
    },
    "masseter": {
        "L": {"left": [("ell", 13, 17, 4, 5)]},
        "R": {"right": [("ell", 86, 17, 4, 5)]},
    },
    "splenius": {
        "L": {"left": [("seg", 18, 12, 34, 24, 6)]},
        "R": {"right": [("seg", 80, 12, 64, 22, 6)]},
    },
    "brachiocephalicus": {
        "L": {"left": [("seg", 14, 13, 31, 46, 4)]},
        "R": {"right": [("seg", 84, 13, 68, 46, 4)]},
        "F": {"right": [("seg", 17, 27, 15, 47, 3)], "left": [("seg", 27, 27, 30, 47, 3)]},
    },
    "cervical vertebrae C1 to C3": {
        "L": {"left": [("seg", 15, 12, 21, 24, 4)]},
        "R": {"right": [("seg", 84, 12, 78, 24, 4)]},
    },
    "cervical vertebrae C4 to C6": {
        "L": {"left": [("seg", 22, 27, 28, 41, 4)]},
        "R": {"right": [("seg", 76, 27, 70, 41, 4)]},
    },
    "trapezius": {
        "L": {"left": [("ell", 39, 23, 6, 4)]},
        "R": {"right": [("ell", 58, 23, 6, 4)]},
    },
    "rhomboids": {
        "L": {"left": [("ell", 37, 19, 4, 3)]},
        "R": {"right": [("ell", 60, 19, 4, 3)]},
    },
    "subscapularis": {
        "L": {"left": [("seg", 38, 27, 33, 47, 5)]},
        "R": {"right": [("seg", 60, 27, 64, 47, 5)]},
    },
    "triceps": {
        "L": {"left": [("ell", 35, 51, 4, 5)]},
        "R": {"right": [("ell", 62, 51, 4, 5)]},
    },
    "pectorals": {
        "L": {"left": [("ell", 30, 52, 3, 6)]},
        "R": {"right": [("ell", 67, 52, 3, 6)]},
        "F": {"right": [("ell", 13, 46, 6, 7)], "left": [("ell", 31, 46, 6, 7)]},
    },
    "latissimus dorsi": {
        "L": {"left": [("ell", 50, 36, 7, 5)]},
        "R": {"right": [("ell", 48, 36, 7, 5)]},
    },
    "longissimus (epaxials)": {
        "L": {"left": [("seg", 44, 27, 70, 27, 5)]},
        "R": {"right": [("seg", 54, 26, 27, 26, 5)]},
    },
    "lumbosacral region": {
        "L": {"left": [("ell", 71, 25, 3, 3)]},
        "R": {"right": [("ell", 25, 25, 3, 3)]},
        "B": {"left": [("ell", 77, 27, 3, 2)], "right": [("ell", 77, 27, 3, 2)]},
    },
    "abdominal obliques": {
        "L": {"left": [("ell", 57, 46, 10, 6)]},
        "R": {"right": [("ell", 40, 46, 10, 6)]},
    },
    "gluteals": {
        "L": {"left": [("ell", 76, 30, 6, 6)]},
        "R": {"right": [("ell", 21, 30, 6, 6)]},
        "B": {"left": [("ell", 66, 36, 5, 5)], "right": [("ell", 88, 36, 5, 5)]},
    },
    "tensor fasciae latae (TFL)": {
        "L": {"left": [("seg", 69, 33, 72, 49, 4)]},
        "R": {"right": [("seg", 28, 33, 25, 49, 4)]},
    },
    "hamstrings (biceps femoris)": {
        "L": {"left": [("seg", 83, 30, 86, 55, 5)]},
        "R": {"right": [("seg", 14, 30, 12, 55, 5)]},
        "B": {"left": [("seg", 64, 40, 64, 57, 4)], "right": [("seg", 90, 40, 90, 57, 4)]},
    },
    "semitendinosus": {
        "L": {"left": [("seg", 89, 35, 89, 58, 3)]},
        "R": {"right": [("seg", 9, 35, 9, 58, 3)]},
        "B": {"left": [("seg", 72, 42, 72, 57, 3)], "right": [("seg", 82, 42, 82, 57, 3)]},
    },
    "gastrocnemius": {
        "L": {"left": [("seg", 84, 57, 87, 70, 3)]},
        "R": {"right": [("seg", 14, 57, 11, 70, 3)]},
        "B": {"left": [("seg", 66, 60, 67, 70, 3)], "right": [("seg", 88, 60, 87, 70, 3)]},
    },
    "hind long digital extensor": {
        "L": {"left": [("seg", 77, 60, 79, 82, 2.5)]},
        "R": {"right": [("seg", 21, 60, 19, 82, 2.5)]},
    },
    "hind lateral digital extensor": {
        "L": {"left": [("seg", 81, 61, 82, 80, 2.5)]},
        "R": {"right": [("seg", 17, 61, 16, 80, 2.5)]},
    },
}

FINDINGS = ("tension", "sensitivity")
SIDES = ("left", "right", "both")


def shapes_for(view: str, muscle: str, side: str) -> list[tuple]:
    places = MUSCLES.get(muscle, {}).get(view, {})
    sides = ("left", "right") if side == "both" else (side,)
    return [shape for s in sides for shape in places.get(s, [])]
