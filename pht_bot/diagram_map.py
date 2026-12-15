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
        "L": {"left": [("poly", [(33, 50.5), (36, 46), (39.5, 41.5), (41.2, 38), (41.6, 45), (41.2, 52), (40, 55),
                                 (37, 55.5), (34.5, 54)])]},
        "R": {"right": [("poly", [(58, 38), (59.5, 41.5), (63, 45.5), (66.5, 49.5), (65, 54), (62, 55.5), (59, 55.5),
                                  (57.8, 52), (57.6, 45)])]},
    },
    # From the point of the shoulder (supraglenoid tubercle) down the front of the humerus to just below and in
    # front of the elbow (radial tuberosity). It lies deep to brachiocephalicus, so this marks where it sits beneath.
    "biceps brachii": {
        "L": {"left": [("poly", [(27.8, 45.5), (29.8, 46.5), (31.5, 50), (33.5, 54), (34, 57.5), (32.5, 57.8),
                                 (30, 54), (28.2, 50)])]},
        "R": {"right": [("poly", [(71.8, 47), (70, 48), (68.5, 50.5), (66.6, 54), (66.3, 57.5), (68, 57.3),
                                  (70.8, 54), (72.3, 50)])]},
    },
    "pectorals": {
        "L": {"left": [("ell", 30, 52, 3, 6)]},
        "R": {"right": [("ell", 67, 52, 3, 6)]},
        "F": {"right": [("ell", 13, 46, 6, 7)], "left": [("ell", 31, 46, 6, 7)]},
    },
    "latissimus dorsi": {
        "L": {"left": [("poly", [(41.5, 33), (44, 28.2), (50, 30.3), (55, 30.6), (57, 31.2), (50, 37), (45, 41),
                                 (42.3, 44), (41.6, 40)])]},
        "R": {"right": [("poly", [(57.8, 33), (56, 28.3), (50, 29.6), (43, 29.9), (42, 30.5), (48, 36), (53, 40.5),
                                  (56.5, 44), (57.6, 40)])]},
    },
    "longissimus (epaxials)": {
        "L": {"left": [("poly", [(44, 24.3), (55, 24.8), (63, 24.5), (70, 23.8), (70.5, 26), (68, 28.3),
                                 (60, 29.2), (55, 30.3), (50, 30), (44, 27)])]},
        "R": {"right": [("poly", [(28.5, 27), (40, 26.2), (50, 25.6), (56, 24.6), (56, 28), (50, 29.5),
                                  (42, 29.8), (34, 29.2), (30, 28.8)])]},
    },
    "lumbosacral region": {
        "L": {"left": [("ell", 68.3, 25, 2.6, 2.6)]},
        "R": {"right": [("ell", 28, 26.2, 2.6, 2.6)]},
        "B": {"left": [("ell", 78, 25, 3, 1.8)], "right": [("ell", 78, 25, 3, 1.8)]},
    },
    "sacroiliac joint": {
        "L": {"left": [("ell", 71.5, 25, 2.2, 2.4)]},
        "R": {"right": [("ell", 24.7, 25.5, 2.2, 2.4)]},
        "B": {"left": [("ell", 75.5, 27.5, 2, 1.8)], "right": [("ell", 81.5, 27.5, 2, 1.8)]},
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
        "B": {"left": [("poly", [(62, 34), (67, 29), (73, 26.5), (77.5, 26), (72, 30.5), (66, 36), (62.5, 40)])],
              "right": [("poly", [(95, 34), (90, 29), (84, 26.5), (79.5, 26), (85, 30.5), (91, 36), (94.5, 40)])]},
    },
    "tensor fasciae latae (TFL)": {
        "L": {"left": [("seg", 69, 33, 72, 49, 4)]},
        "R": {"right": [("seg", 28, 33, 25, 49, 4)]},
    },
    "hamstrings (biceps femoris)": {
        "L": {"left": [("poly", [(81.5, 27), (84.5, 28), (86.8, 34), (87.3, 42), (87, 50), (86, 55.5), (83, 57),
                                 (80.5, 55), (79.8, 50), (81, 45), (82.4, 40), (82.4, 33)])]},
        "R": {"right": [("poly", [(17.5, 27.5), (14.5, 28.5), (12.8, 34), (12.6, 42), (13, 50), (14, 55.5), (17, 57),
                                  (19.5, 55), (20, 50), (19, 45), (17.6, 40), (17.6, 33)])]},
        "B": {"left": [("poly", [(61.5, 40), (66, 36), (67.5, 42), (68.5, 50), (68, 57), (65.5, 60), (62, 55),
                                 (60.5, 48)])],
              "right": [("poly", [(95.5, 40), (91, 36), (89.5, 42), (88.5, 50), (89, 57), (91.5, 60), (95, 55),
                                  (96.5, 48)])]},
    },
    "semitendinosus": {
        "L": {"left": [("poly", [(85.5, 28.5), (87.5, 30), (89.5, 38), (89.7, 46), (89, 52), (88, 57), (86.8, 56),
                                 (87.5, 48), (87.6, 40), (86.8, 33)])]},
        "R": {"right": [("poly", [(14.5, 28.5), (12.5, 30), (10.5, 38), (10.3, 46), (11, 52), (12, 57), (13.2, 56),
                                  (12.6, 48), (12.5, 40), (13.2, 33)])]},
        "B": {"left": [("poly", [(67.5, 38), (71, 33), (73, 40), (73.5, 50), (72.5, 57), (69.5, 58), (68.5, 50)])],
              "right": [("poly", [(86.5, 33), (89.5, 38), (88.5, 50), (87.5, 58), (85, 57), (86, 50), (86.5, 42)])]},
    },
    "semimembranosus": {
        # Either side of the tail, not over it.
        "B": {"left": [("poly", [(77, 31), (74.5, 33), (74.2, 42), (74.5, 50), (76, 55), (77.5, 54), (77.5, 45),
                                 (77.3, 36)])],
              "right": [("poly", [(83.5, 31), (86, 33), (86.3, 42), (85.8, 50), (84.5, 55), (83, 54), (83, 45),
                                  (83, 36)])]},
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
