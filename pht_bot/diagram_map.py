"""Where each muscle sits on the evaluation sheet's horse diagrams, so findings can be highlighted.

Positions are percentages of each diagram image's width and height, measured on the practice's
current diagrams (horse_left.jpg, horse_right.jpg, horse_front_rear.jpg). If those images are
replaced with differently framed ones, these positions need re-measuring.

Shapes: ("poly", [(x, y), ...]) follows a muscle's outline on the drawing; ("seg", x1, y1, x2, y2, width) is a
band along a muscle; ("ell", cx, cy, rx, ry) is an oval.
Views: "L" left side (horse_left), "R" right side (horse_right), and on horse_front_rear "F" front
(the horse's right is on the viewer's left) and "B" behind (the horse's left is on the viewer's left).
"""

# muscle: {view: {side: [shapes]}}. Lateral views only show their own side.
MUSCLES: dict[str, dict] = {
    "poll (rectus capitis, obliquus capitis)": {
        "L": {"left": [("poly", [(13, 4.5), (17, 8.5), (13.5, 10.5)])]},
        "R": {"right": [("poly", [(86.5, 4), (83, 8.5), (87, 10)])]},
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
        "L": {"left": [("poly", [(17, 10), (20.5, 9), (24, 16), (28.5, 26), (31, 34), (33, 44), (32, 50),
                                 (29.5, 47), (26.5, 38), (23.5, 29), (20.5, 20)])]},
        "R": {"right": [("poly", [(81.5, 9), (84, 10), (80, 18), (75.5, 27), (72, 36), (70, 45), (68, 49),
                                  (66.5, 46), (68, 37), (70.5, 28), (75, 19), (78.5, 12)])]},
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
    "subclavius (deep cranial pectoral)": {
        "L": {"left": [("poly", [(31, 37), (32.8, 35), (34, 41), (33.6, 48), (32.2, 51), (31.2, 45)])]},
        "R": {"right": [("poly", [(66.2, 36), (67.8, 39), (67.6, 47), (66.4, 51), (65.2, 46), (65.3, 40)])]},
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
        "L": {"left": [("poly", [(44, 24.3), (55, 24.8), (63, 24.5), (70, 23.8), (70.5, 26), (68, 28.3),
                                 (60, 29.2), (55, 30.3), (50, 30), (44, 27)])]},
        "R": {"right": [("poly", [(28.5, 27), (40, 26.2), (50, 25.6), (56, 24.6), (56, 28), (50, 29.5),
                                  (42, 29.8), (34, 29.2), (30, 28.8)])]},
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
    "gluteals (gluteus medius)": {
        "L": {"left": [("poly", [(69.5, 26), (72, 24.5), (76, 24), (79.5, 24.7), (81, 28), (82, 33), (82.3, 38),
                                 (81.5, 43), (79.5, 45), (77, 40.5), (74.5, 35.5), (72, 31)])]},
        "R": {"right": [("poly", [(29.5, 27), (26, 25), (22, 24.5), (18.5, 25.5), (17.6, 30), (17.3, 36),
                                  (17.8, 42), (19.5, 46), (21.5, 42), (24, 37), (27, 32)])]},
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
        "L": {"left": [("poly", [(85.5, 58), (87.5, 58.5), (89, 66), (88.6, 71), (87.3, 69.5)])]},
        "R": {"right": [("poly", [(11.5, 58), (13.5, 58.5), (13, 69.5), (11.8, 71), (10.8, 66)])]},
        "B": {"left": [("seg", 66, 60, 67, 70, 3)], "right": [("seg", 88, 60, 87, 70, 3)]},
    },
    "gastrocnemius insertion (point of hock)": {
        "L": {"left": [("ell", 89, 71.5, 1.2, 1.6)]},
        "R": {"right": [("ell", 11, 71.5, 1.2, 1.6)]},
    },
    "hind long digital extensor": {
        "L": {"left": [("poly", [(80.3, 60.5), (82.5, 60), (85.5, 69), (84.5, 71), (83, 70)])]},
        "R": {"right": [("poly", [(17.3, 59.5), (19.8, 59.5), (16.6, 69.5), (14.8, 70)])]},
    },
    "hind lateral digital extensor": {
        "L": {"left": [("poly", [(82.8, 60), (85, 60.5), (87, 69), (85.7, 70.5)])]},
        "R": {"right": [("poly", [(15.2, 60), (17.3, 59.5), (14.8, 70), (13.2, 69.5)])]},
    },
}

FINDINGS = ("tension", "sensitivity")
SIDES = ("left", "right", "both")


def shapes_for(view: str, muscle: str, side: str) -> list[tuple]:
    places = MUSCLES.get(muscle, {}).get(view, {})
    sides = ("left", "right") if side == "both" else (side,)
    return [shape for s in sides for shape in places.get(s, [])]
