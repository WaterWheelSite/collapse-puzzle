"""Level graph specifications for Collapse Puzzle. Generates data/levels/*.json and data/echo-tablets.json."""

def S_fix(sid, side, cap):
    return {"id": sid, "side": side, "capacity": cap, "kind": "fixedPillar"}


def S_key(sid, side, obj):
    return {"id": sid, "side": side, "capacity": 2, "kind": "keyStone", "objectId": obj}


def O(result, slot, hazard=None):
    return {"result": result, "landingSlot": slot, "hazardLink": hazard}


def span(sid, weight, supports, outcomes, hinge=None, fixed_extra=0, reveal=False):
    return {
        "id": sid,
        "selfWeight": weight,
        "fixedExtraLoad": fixed_extra,
        "supports": supports,
        "hingeSide": hinge,
        "outcomes": outcomes,
        "revealCapId": f"CAP-{sid}" if reveal else None,
        "childSpanIds": [],
    }


def struct(sid, name, spans, reveal=False):
    return {"id": sid, "name": name, "revealCapId": f"CAP-{sid}" if reveal else None, "spans": spans}


def key(oid, support_id):
    return {"id": oid, "kind": "keyStone", "location": "support", "supportId": support_id}


def rack(oid, kind):
    return {"id": oid, "kind": kind, "location": "rack"}


def socket(sid, accepts, target_span, side, capacity=2):
    return {"id": sid, "accepts": accepts, "targetSpanId": target_span, "side": side, "capacity": capacity}


def link(lid, pstruct, pspan, tstruct, tspan, lose_support):
    return {
        "id": lid,
        "parentStructureId": pstruct,
        "parentSpanId": pspan,
        "targetStructureId": tstruct,
        "targetSpanId": tspan,
        "loseSupportId": lose_support,
    }


def cw(cid, slots, loads, start=0):
    return {"id": cid, "weight": 3, "slotIndices": slots, "loads": {str(k): v for k, v in loads.items()}, "startSlot": start}


def hazard(hid, kind, route_blocking=True):
    return {"id": hid, "kind": kind, "routeBlocking": route_blocking}


# Action helpers for hintSolution
def A_pick(oid):
    return {"action": "pickup", "object": oid}


def A_place(oid, sid):
    return {"action": "place", "object": oid, "socket": sid}


def A_extract(oid):
    return {"action": "extract", "object": oid}


def A_heave(oid, slot):
    return {"action": "heave", "object": oid, "toSlot": slot}


LEVELS = []


def level(level_id, title, tier, ltype, minutes, par, music, before, after, structures, objects, sockets, links,
          cws=(), hazards=(), reveals=(), paths=(), steward=None, ending=False, fail=False, hint=()):
    chapter_num = int(level_id.split("-")[1])
    index = int(level_id.split("-")[2])
    digits = level_id.split("-")[1] + level_id.split("-")[2]
    d = {
        "schema": "collapse-level/1",
        "id": level_id,
        "chapter": f"CHAP-{chapter_num:02d}",
        "index": index,
        "titleKey": f"level.{level_id}.title",
        "title": title,
        "tier": tier,
        "type": ltype,
        "estimatedMinutes": minutes,
        "parActions": par,
        "failEnabled": fail,
        "hazardsEnabled": bool(hazards),
        "music": music,
        "storyBefore": list(before),
        "storyAfter": list(after),
        "echoTablet": f"ECHO-{digits[:2]}-{digits[2:]}",
        "archiveEntry": f"ARC-{(chapter_num - 1) * 6 + index:03d}",
        "stewardGoal": steward,
        "endingChoice": ending,
        "structures": structures,
        "objects": objects,
        "sockets": sockets,
        "chainLinks": links,
        "counterweights": list(cws),
        "hazards": list(hazards),
        "goals": {"requiredReveals": list(reveals), "requiredPaths": list(paths)},
        "hintSolution": list(hint),
    }
    LEVELS.append(d)
    return d


# ------------------------------------------------------------------ Chapter 1 — The First Collapse
level(
    "LVL-01-01", "A Stone Awakens", "Tutorial", "Tutorial", 2, 1, "MUS-003",
    ["STB-001"], [],
    [
        struct("STR-0101-A", "First Arch", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0101"), "R": O("blocker", "blocker_0101")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1")], [], [], [],
    reveals=["STR-0101-A"], paths=["bridge_0101"], hint=[A_extract("key_a")],
)

level(
    "LVL-01-02", "The Leaning Lintel", "Tutorial", "Tutorial", 3, 1, "MUS-003",
    ["STB-002"], [],
    [
        struct("STR-0102-A", "Leaning Lintel", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0102"), "R": O("bridge", "bridge_0102")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1")], [], [], [],
    reveals=["STR-0102-A"], paths=["bridge_0102"], hint=[A_extract("key_a")],
)

level(
    "LVL-01-03", "Two Pillars Down", "Easy", "Standard", 3, 1, "MUS-003",
    ["STB-003"], [],
    [
        struct("STR-0103-A", "Lower Pillar Arch", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0103_a"), "R": O("blocker", "blocker_0103_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0103-B", "Upper Pillar Span", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0103_b"), "R": O("blocker", "blocker_0103_b")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1")], [],
    [link("LNK-0103-1", "STR-0103-A", "A1", "STR-0103-B", "B1", "B-L1")], [],
    reveals=["STR-0103-A", "STR-0103-B"], paths=["bridge_0103_a", "bridge_0103_b"], hint=[A_extract("key_a")],
)

level(
    "LVL-01-04", "The Listening Arch", "Easy", "Relax", 3, 2, "MUS-003",
    ["STB-004"], [],
    [
        struct("STR-0104-A", "Listening Arch", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0104_a"), "R": O("blocker", "blocker_0104_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0104-B", "Listening Gallery", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0104_b"), "R": O("blocker", "blocker_0104_br")})
        ]),
    ],
    [key("key_a", "A-L1"), rack("brace_a", "brace")], [socket("SOC-0104-1", "brace", "B1", "R")],
    [link("LNK-0104-1", "STR-0104-A", "A1", "STR-0104-B", "B1", "B-R1")], [],
    reveals=["STR-0104-A"], paths=["bridge_0104_a"],
    hint=[A_pick("brace_a"), A_place("brace_a", "SOC-0104-1"), A_extract("key_a")],
)

level(
    "LVL-01-05", "Crossed Beams", "Medium", "Standard", 5, 2, "MUS-003",
    ["STB-005"], [],
    [
        struct("STR-0105-A", "Practice Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0105_a"), "R": O("bridge", "bridge_0105_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0105-B", "Spillway Span", [
            span("B1", 5, [S_fix("B-L1", "L", 3), S_key("B-R1", "R", "key_b")],
                 {"L": O("blocker", "blocker_0105_b"), "R": O("bridge", "bridge_0105_b")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_b", "B-R1")], [], [],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"})],
    reveals=["STR-0105-A", "STR-0105-B"], paths=["bridge_0105_a", "bridge_0105_b"],
    hint=[A_heave("cw_a", 1), A_extract("key_b")],
)

level(
    "LVL-01-06", "The First Light Tower", "Hard", "Story", 7, 4, "MUS-003",
    ["STB-006"], ["STB-025"],
    [
        struct("STR-0106-A", "West Buttress", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0106_a"), "R": O("platform", "platform_0106_a")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0106-B", "First Light Tower", [
            span("B1", 5, [S_fix("B-L1", "L", 3), S_key("B-R1", "R", "key_b")],
                 {"L": O("bridge", "bridge_0106_b"), "R": O("blocker", "blocker_0106_b")}, reveal=True)
        ], reveal=True),
        struct("STR-0106-C", "Tower Crown", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0106_c"), "R": O("bridge", "bridge_0106_c")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0106-D", "Grove Arch", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0106_d"), "R": O("blocker", "blocker_0106_dr")})
        ]),
    ],
    [key("key_a", "A-L1"), key("key_b", "B-R1"), rack("fulcrum_a", "fulcrum"), rack("brace_steward", "brace")],
    [socket("SOC-0106-H", "hinge", "B1", "L", 0), socket("SOC-0106-S", "brace", "D1", "R")],
    [
        link("LNK-0106-1", "STR-0106-B", "B1", "STR-0106-C", "C1", "C-L1"),
        link("LNK-0106-2", "STR-0106-B", "B1", "STR-0106-D", "D1", "D-R1"),
    ],
    reveals=["STR-0106-A", "STR-0106-B", "STR-0106-C"], paths=["platform_0106_a", "bridge_0106_b", "bridge_0106_c"],
    steward={"id": "LEGACY-FOREST", "label": "Preserve the Grove Arch", "targetStructureId": "STR-0106-D",
             "braceObjectId": "brace_steward", "socketId": "SOC-0106-S"},
    hint=[A_extract("key_a"), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0106-H"),
          A_pick("brace_steward"), A_place("brace_steward", "SOC-0106-S"), A_extract("key_b")],
)

# ------------------------------------------------------------------ Chapter 2 — Beneath the Surface
level(
    "LVL-02-01", "Rootbound Gate", "Easy", "Standard", 4, 2, "MUS-004",
    ["STB-007"], [],
    [
        struct("STR-0201-A", "Rootbound Gate", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0201_a"), "R": O("bridge", "bridge_0201_a")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), rack("fulcrum_a", "fulcrum")], [socket("SOC-0201-H", "hinge", "A1", "R", 0)], [], [],
    reveals=["STR-0201-A"], paths=["bridge_0201_a"],
    hint=[A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0201-H"), A_extract("key_a")],
)

level(
    "LVL-02-02", "The Sunken Rail", "Easy", "Standard", 4, 2, "MUS-004",
    ["STB-008"], [],
    [
        struct("STR-0202-A", "Rail Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0202_a"), "R": O("bridge", "bridge_0202_a")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0202-B", "Sunken Span", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 1)],
                 {"L": O("bridge", "bridge_0202_b"), "R": O("blocker", "blocker_0202_b")}, reveal=True)
        ], reveal=True),
        struct("STR-0202-C", "Ties Span", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_key("C-R1", "R", "key_c")],
                 {"L": O("blocker", "blocker_0202_c"), "R": O("bridge", "bridge_0202_c")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_c", "C-R1")], [],
    [link("LNK-0202-1", "STR-0202-A", "A1", "STR-0202-B", "B1", "B-L1")], [],
    reveals=["STR-0202-A", "STR-0202-B", "STR-0202-C"],
    paths=["bridge_0202_a", "bridge_0202_b", "bridge_0202_c"],
    hint=[A_extract("key_a"), A_extract("key_c")],
)

level(
    "LVL-02-03", "Lantern Wells", "Medium", "Standard", 5, 3, "MUS-004",
    ["STB-009"], [],
    [
        struct("STR-0203-A", "Well Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0203_a"), "R": O("blocker", "blocker_0203_haz_a", "HZ-0203-WATER")}, reveal=True)
        ], reveal=True),
        struct("STR-0203-B", "Cistern Span", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_key("B-R1", "R", "key_b")],
                 {"L": O("bridge", "bridge_0203_b"), "R": O("blocker", "blocker_0203_haz_b", "HZ-0203-WATER")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_b", "B-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0203-H", "hinge", "B1", "L", 0)], [], [],
    [hazard("HZ-0203-WATER", "waterSeal", True)],
    reveals=["STR-0203-A", "STR-0203-B"], paths=["bridge_0203_a", "bridge_0203_b"], fail=True,
    hint=[A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0203-H"), A_extract("key_b"), A_extract("key_a")],
)

level(
    "LVL-02-04", "Glimmer Grove", "Easy", "Relax", 4, 4, "MUS-004",
    ["STB-010"], [],
    [
        struct("STR-0204-A", "Grove Arch", [
            span("A1", 3, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0204_a"), "R": O("blocker", "blocker_0204_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0204-B", "Grove Terrace", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0204_b"), "R": O("bridge", "bridge_0204_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0204-C", "Moss Span", [
            span("C1", 4, [S_key("C-L1", "L", "key_c"), S_fix("C-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0204_c"), "R": O("blocker", "blocker_0204_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0204-D", "Lantern Span", [
            span("D1", 4, [S_key("D-L1", "L", "key_d"), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0204_d"), "R": O("bridge", "bridge_0204_d")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_c", "C-L1"), key("key_d", "D-L1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0204-H", "hinge", "D1", "R", 0)],
    [link("LNK-0204-1", "STR-0204-A", "A1", "STR-0204-B", "B1", "B-L1")], [],
    reveals=["STR-0204-A", "STR-0204-B", "STR-0204-C", "STR-0204-D"],
    paths=["bridge_0204_a", "bridge_0204_b", "bridge_0204_c", "bridge_0204_d"],
    hint=[A_extract("key_a"), A_extract("key_c"), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0204-H"), A_extract("key_d")],
)

level(
    "LVL-02-05", "The Hanging Street", "Hard", "Standard", 6, 3, "MUS-004",
    ["STB-011"], [],
    [
        struct("STR-0205-A", "Street Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0205_a"), "R": O("blocker", "blocker_0205_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0205-B", "Hanging Terrace", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0205_b"), "R": O("bridge", "bridge_0205_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0205-C", "Lower Lane", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0205_c"), "R": O("bridge", "bridge_0205_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0205-D", "Rain Gallery", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0205_d"), "R": O("blocker", "blocker_0205_d")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0205-E", "East Span", [
            span("E1", 5, [S_fix("E-L1", "L", 3), S_key("E-R1", "R", "key_e")],
                 {"L": O("bridge", "bridge_0205_e"), "R": O("blocker", "blocker_0205_haz", "HZ-0205-WATER")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_e", "E-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0205-H", "hinge", "E1", "L", 0)],
    [
        link("LNK-0205-1", "STR-0205-A", "A1", "STR-0205-B", "B1", "B-L1"),
        link("LNK-0205-2", "STR-0205-B", "B1", "STR-0205-C", "C1", "C-R1"),
        link("LNK-0205-3", "STR-0205-C", "C1", "STR-0205-D", "D1", "D-L1"),
    ],
    [], [hazard("HZ-0205-WATER", "waterSeal", True)],
    reveals=["STR-0205-A", "STR-0205-B", "STR-0205-C", "STR-0205-D", "STR-0205-E"],
    paths=["bridge_0205_a", "bridge_0205_b", "bridge_0205_c", "bridge_0205_d", "bridge_0205_e"], fail=True,
    hint=[A_extract("key_a"), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0205-H"), A_extract("key_e")],
)

level(
    "LVL-02-06", "The Lantern Span", "Hard", "Story", 8, 5, "MUS-004",
    ["STB-012", "STB-029"], ["STB-026"],
    [
        struct("STR-0206-A", "Bridge Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0206_a"), "R": O("blocker", "blocker_0206_haz_a", "HZ-0206-NEST")}, reveal=True)
        ], reveal=True),
        struct("STR-0206-B", "Bridge Rib", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0206_b"), "R": O("bridge", "bridge_0206_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0206-C", "Lantern Deck", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0206_c"), "R": O("bridge", "bridge_0206_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0206-D", "Mural Gallery", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0206_d"), "R": O("blocker", "blocker_0206_dr")})
        ]),
        struct("STR-0206-E", "East Lantern Span", [
            span("E1", 5, [S_fix("E-L1", "L", 3), S_key("E-R1", "R", "key_e")],
                 {"L": O("bridge", "bridge_0206_e"), "R": O("blocker", "blocker_0206_haz_e", "HZ-0206-NEST")}, reveal=True)
        ], reveal=True),
        struct("STR-0206-F", "South Lantern Span", [
            span("F1", 3, [S_fix("F-L1", "L", 2), S_fix("F-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0206_f"), "R": O("bridge", "bridge_0206_f")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_e", "E-R1"), rack("fulcrum_a", "fulcrum"), rack("brace_steward", "brace")],
    [socket("SOC-0206-H", "hinge", "E1", "L", 0), socket("SOC-0206-S", "brace", "D1", "R")],
    [
        link("LNK-0206-1", "STR-0206-A", "A1", "STR-0206-B", "B1", "B-L1"),
        link("LNK-0206-2", "STR-0206-B", "B1", "STR-0206-C", "C1", "C-R1"),
        link("LNK-0206-3", "STR-0206-C", "C1", "STR-0206-D", "D1", "D-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "F1"})],
    [hazard("HZ-0206-NEST", "crawlerNest", True)],
    reveals=["STR-0206-A", "STR-0206-B", "STR-0206-C", "STR-0206-E", "STR-0206-F"],
    paths=["bridge_0206_a", "bridge_0206_b", "bridge_0206_c", "bridge_0206_e", "bridge_0206_f"], fail=True,
    steward={"id": "LEGACY-GALLERY", "label": "Preserve the Mural Gallery", "targetStructureId": "STR-0206-D",
             "braceObjectId": "brace_steward", "socketId": "SOC-0206-S"},
    hint=[A_pick("brace_steward"), A_place("brace_steward", "SOC-0206-S"), A_extract("key_a"),
          A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0206-H"), A_extract("key_e"), A_heave("cw_a", 1)],
)

# ------------------------------------------------------------------ Chapter 3 — The Buried Truth
level(
    "LVL-03-01", "Sleepers' Junction", "Medium", "Standard", 5, 3, "MUS-005",
    ["STB-013"], [],
    [
        struct("STR-0301-A", "Junction Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0301_a"), "R": O("bridge", "bridge_0301_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0301-B", "Sleeper's Span", [
            span("B1", 5, [S_fix("B-L1", "L", 3), S_key("B-R1", "R", "key_b")],
                 {"L": O("bridge", "bridge_0301_b"), "R": O("blocker", "blocker_0301_b")}, reveal=True)
        ], reveal=True),
        struct("STR-0301-C", "Signal Gallery", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0301_c"), "R": O("bridge", "bridge_0301_c")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_b", "B-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0301-H", "hinge", "B1", "L", 0)],
    [link("LNK-0301-1", "STR-0301-A", "A1", "STR-0301-C", "C1", "C-L1")],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"})],
    reveals=["STR-0301-A", "STR-0301-B", "STR-0301-C"],
    paths=["bridge_0301_a", "bridge_0301_b", "bridge_0301_c"],
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0301-H"), A_extract("key_b")],
)

level(
    "LVL-03-02", "The Tilted Carriage", "Hard", "Standard", 6, 4, "MUS-005",
    ["STB-014", "STB-030"], [],
    [
        struct("STR-0302-A", "Tilted Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0302_a"), "R": O("bridge", "bridge_0302_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0302-B", "Carriage Beam", [
            span("B1", 4, [S_key("B-L1", "L", "key_b"), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0302_b"), "R": O("bridge", "bridge_0302_b")}, reveal=True)
        ], reveal=True),
        struct("STR-0302-C", "Axle Span", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0302_c"), "R": O("blocker", "blocker_0302_c")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0302-D", "Freight Span", [
            span("D1", 4, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0302_d"), "R": O("blocker", "blocker_0302_d")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_b", "B-L1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0302-H", "hinge", "B1", "R", 0)],
    [link("LNK-0302-1", "STR-0302-B", "B1", "STR-0302-C", "C1", "C-R1")],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"}), cw("cw_b", [0, 1], {0: None, 1: "D1"})],
    reveals=["STR-0302-A", "STR-0302-B", "STR-0302-C", "STR-0302-D"],
    paths=["bridge_0302_a", "bridge_0302_b", "bridge_0302_c", "bridge_0302_d"],
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0302-H"), A_extract("key_b"), A_heave("cw_b", 1)],
)

level(
    "LVL-03-03", "Words in the Wall", "Medium", "Standard", 5, 4, "MUS-005",
    ["STB-015"], [],
    [
        struct("STR-0303-A", "Inscription Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0303_a"), "R": O("bridge", "bridge_0303_a")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0303-B", "Wall Span", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0303_b"), "R": O("blocker", "blocker_0303_b")}, reveal=True)
        ], reveal=True),
        struct("STR-0303-C", "Rubble Span", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0303_c"), "R": O("bridge", "bridge_0303_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0303-D", "Script Span", [
            span("D1", 4, [S_fix("D-L1", "L", 2), S_key("D-R1", "R", "key_d")],
                 {"L": O("bridge", "bridge_0303_d"), "R": O("blocker", "blocker_0303_d")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_d", "D-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0303-H", "hinge", "D1", "L", 0)],
    [link("LNK-0303-1", "STR-0303-A", "A1", "STR-0303-B", "B1", "B-L1")],
    [cw("cw_a", [0, 1], {0: None, 1: "C1"})],
    reveals=["STR-0303-A", "STR-0303-B", "STR-0303-C", "STR-0303-D"],
    paths=["bridge_0303_a", "bridge_0303_b", "bridge_0303_c", "bridge_0303_d"],
    hint=[A_extract("key_a"), A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0303-H"), A_extract("key_d")],
)

level(
    "LVL-03-04", "The Echo Cistern", "Easy", "Relax", 5, 4, "MUS-005",
    ["STB-016"], [],
    [
        struct("STR-0304-A", "Cistern Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0304_a"), "R": O("blocker", "blocker_0304_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0304-B", "Cistern Dome", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0304_b"), "R": O("bridge", "bridge_0304_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0304-C", "Dry Basin Span", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0304_c"), "R": O("blocker", "blocker_0304_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0304-D", "Echo Lip", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_key("D-R1", "R", "key_d")],
                 {"L": O("bridge", "bridge_0304_d"), "R": O("blocker", "blocker_0304_d")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_d", "D-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0304-H", "hinge", "D1", "L", 0)],
    [link("LNK-0304-1", "STR-0304-A", "A1", "STR-0304-B", "B1", "B-L1")],
    [cw("cw_a", [0, 1], {0: None, 1: "C1"})],
    reveals=["STR-0304-A", "STR-0304-B", "STR-0304-C", "STR-0304-D"],
    paths=["bridge_0304_a", "bridge_0304_b", "bridge_0304_c", "bridge_0304_d"],
    hint=[A_extract("key_a"), A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0304-H"), A_extract("key_d")],
)

level(
    "LVL-03-05", "The Stair of Nine Pillars", "Hard", "Challenge", 7, 5, "MUS-005",
    ["STB-017"], [],
    [
        struct("STR-0305-A", "Stair Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0305_a"), "R": O("bridge", "bridge_0305_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0305-B", "Second Landing", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0305_b"), "R": O("blocker", "blocker_0305_b")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0305-C", "Third Landing", [
            span("C1", 4, [S_key("C-L1", "L", "key_c"), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0305_c"), "R": O("bridge", "bridge_0305_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0305-D", "Fourth Landing", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0305_d"), "R": O("bridge", "bridge_0305_d")}, reveal=True)
        ], reveal=True),
        struct("STR-0305-E", "Fifth Landing", [
            span("E1", 4, [S_key("E-L1", "L", "key_e"), S_fix("E-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0305_e"), "R": O("blocker", "blocker_0305_e")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0305-F", "Sixth Landing", [
            span("F1", 3, [S_fix("F-L1", "L", 2), S_fix("F-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0305_f"), "R": O("bridge", "bridge_0305_f")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0305-G", "Seventh Landing", [
            span("G1", 4, [S_fix("G-L1", "L", 2), S_fix("G-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0305_g"), "R": O("blocker", "blocker_0305_g")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_c", "C-L1"), key("key_e", "E-L1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0305-H", "hinge", "C1", "R", 0)],
    [
        link("LNK-0305-1", "STR-0305-A", "A1", "STR-0305-B", "B1", "B-L1"),
        link("LNK-0305-2", "STR-0305-C", "C1", "STR-0305-D", "D1", "D-R1"),
        link("LNK-0305-3", "STR-0305-E", "E1", "STR-0305-F", "F1", "F-L1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"}), cw("cw_b", [0, 1], {0: None, 1: "G1"})],
    reveals=[f"STR-0305-{c}" for c in "ABCDEFG"],
    paths=["bridge_0305_a", "bridge_0305_b", "bridge_0305_c", "bridge_0305_d", "bridge_0305_e", "bridge_0305_f", "bridge_0305_g"],
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0305-H"), A_extract("key_c"),
          A_extract("key_e"), A_heave("cw_b", 1)],
)

level(
    "LVL-03-06", "The Hollow Colossus", "Expert", "Story", 9, 6, "MUS-005",
    ["STB-018"], ["STB-027", "STB-031"],
    [
        struct("STR-0306-A", "Left Hand", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0306_a"), "R": O("blocker", "blocker_0306_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0306-B", "Right Forearm", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0306_b"), "R": O("bridge", "bridge_0306_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0306-C", "Hollow Chest", [
            span("C1", 5, [S_fix("C-L1", "L", 3), S_key("C-R1", "R", "key_c")],
                 {"L": O("bridge", "bridge_0306_c"), "R": O("blocker", "blocker_0306_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0306-D", "Archive Vault Floor", [
            span("D1", 4, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0306_d"), "R": O("blocker", "blocker_0306_d")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0306-E", "Memory Loom", [
            span("E1", 3, [S_fix("E-L1", "L", 2), S_fix("E-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0306_e"), "R": O("blocker", "blocker_0306_er")})
        ]),
        struct("STR-0306-F", "Crown of the Builder", [
            span("F1", 4, [S_fix("F-L1", "L", 2), S_fix("F-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0306_f"), "R": O("blocker", "blocker_0306_f")}, reveal=True)
        ], reveal=True),
        struct("STR-0306-G", "Foundation Plinth", [
            span("G1", 5, [S_fix("G-L1", "L", 3), S_key("G-R1", "R", "key_g")],
                 {"L": O("blocker", "blocker_0306_g"), "R": O("bridge", "bridge_0306_g")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_c", "C-R1"), key("key_g", "G-R1"), rack("fulcrum_a", "fulcrum"), rack("brace_steward", "brace")],
    [socket("SOC-0306-H", "hinge", "C1", "L", 0), socket("SOC-0306-S", "brace", "E1", "R")],
    [
        link("LNK-0306-1", "STR-0306-A", "A1", "STR-0306-B", "B1", "B-L1"),
        link("LNK-0306-2", "STR-0306-C", "C1", "STR-0306-D", "D1", "D-R1"),
        link("LNK-0306-3", "STR-0306-C", "C1", "STR-0306-E", "E1", "E-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "F1"})],
    reveals=["STR-0306-A", "STR-0306-B", "STR-0306-C", "STR-0306-D", "STR-0306-F", "STR-0306-G"],
    paths=["bridge_0306_a", "bridge_0306_b", "bridge_0306_c", "bridge_0306_d", "bridge_0306_f", "bridge_0306_g"],
    steward={"id": "LEGACY-ARCHIVE", "label": "Preserve the Memory Loom", "targetStructureId": "STR-0306-E",
             "braceObjectId": "brace_steward", "socketId": "SOC-0306-S"},
    hint=[A_extract("key_a"), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0306-H"),
          A_pick("brace_steward"), A_place("brace_steward", "SOC-0306-S"),
          A_extract("key_c"), A_heave("cw_a", 1), A_extract("key_g")],
)

# ------------------------------------------------------------------ Chapter 4 — The Last Foundation
level(
    "LVL-04-01", "Weight of the World", "Hard", "Standard", 6, 4, "MUS-006",
    ["STB-019"], [],
    [
        struct("STR-0401-A", "World Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0401_a"), "R": O("bridge", "bridge_0401_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0401-B", "Atlas Rib", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0401_b"), "R": O("bridge", "bridge_0401_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0401-C", "Keystone Gallery", [
            span("C1", 4, [S_fix("C-L1", "L", 2), S_key("C-R1", "R", "key_c")],
                 {"L": O("bridge", "bridge_0401_c"), "R": O("blocker", "blocker_0401_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0401-D", "Lower Strata", [
            span("D1", 4, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0401_d"), "R": O("bridge", "bridge_0401_d")}, reveal=True)
        ], reveal=True),
        struct("STR-0401-E", "Foundation Foot", [
            span("E1", 4, [S_fix("E-L1", "L", 2), S_fix("E-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0401_e"), "R": O("blocker", "blocker_0401_e")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_c", "C-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0401-H", "hinge", "C1", "L", 0)],
    [
        link("LNK-0401-1", "STR-0401-A", "A1", "STR-0401-B", "B1", "B-L1"),
        link("LNK-0401-2", "STR-0401-C", "C1", "STR-0401-D", "D1", "D-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"}), cw("cw_b", [0, 1], {0: None, 1: "E1"})],
    reveals=[f"STR-0401-{c}" for c in "ABCDE"],
    paths=["bridge_0401_a", "bridge_0401_b", "bridge_0401_c", "bridge_0401_d", "bridge_0401_e"],
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0401-H"), A_extract("key_c"), A_heave("cw_b", 1)],
)

level(
    "LVL-04-02", "The Keystone Gallery", "Hard", "Standard", 6, 5, "MUS-006",
    ["STB-020"], [],
    [
        struct("STR-0402-A", "North Key Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0402_a"), "R": O("bridge", "bridge_0402_a")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0402-B", "South Key Arch", [
            span("B1", 4, [S_key("B-L1", "L", "key_b"), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0402_b"), "R": O("blocker", "blocker_0402_b")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0402-C", "Gallery Span", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0402_c"), "R": O("blocker", "blocker_0402_c")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0402-D", "Counterweight Niche", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0402_d"), "R": O("bridge", "bridge_0402_d")}, reveal=True)
        ], reveal=True),
        struct("STR-0402-E", "Fulcrum Niche", [
            span("E1", 4, [S_fix("E-L1", "L", 2), S_key("E-R1", "R", "key_e")],
                 {"L": O("bridge", "bridge_0402_e"), "R": O("blocker", "blocker_0402_e")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_b", "B-L1"), key("key_e", "E-R1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0402-H", "hinge", "E1", "L", 0)],
    [link("LNK-0402-1", "STR-0402-A", "A1", "STR-0402-C", "C1", "C-L1")],
    [cw("cw_a", [0, 1], {0: None, 1: "D1"})],
    reveals=[f"STR-0402-{c}" for c in "ABCDE"],
    paths=["bridge_0402_a", "bridge_0402_b", "bridge_0402_c", "bridge_0402_d", "bridge_0402_e"],
    hint=[A_extract("key_a"), A_extract("key_b"), A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0402-H"), A_extract("key_e")],
)

level(
    "LVL-04-03", "Fault Line", "Expert", "Standard", 8, 6, "MUS-006",
    ["STB-021", "STB-032"], [],
    [
        struct("STR-0403-A", "West Fault Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0403_a"), "R": O("blocker", "blocker_0403_haz_a", "HZ-0403-WATER")}, reveal=True)
        ], reveal=True),
        struct("STR-0403-B", "North Fault Span", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_key("B-R1", "R", "key_b")],
                 {"L": O("bridge", "bridge_0403_b"), "R": O("blocker", "blocker_0403_haz_b", "HZ-0403-FLOOR")}, reveal=True)
        ], reveal=True),
        struct("STR-0403-C", "Balance Trestle", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0403_c"), "R": O("bridge", "bridge_0403_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0403-D", "Lower Fault Span", [
            span("D1", 4, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0403_d"), "R": O("bridge", "bridge_0403_d")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0403-E", "Deep Fault Span", [
            span("E1", 3, [S_fix("E-L1", "L", 2), S_fix("E-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0403_e"), "R": O("blocker", "blocker_0403_e")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0403-F", "South Key Span", [
            span("F1", 4, [S_fix("F-L1", "L", 2), S_key("F-R1", "R", "key_f")],
                 {"L": O("bridge", "bridge_0403_f"), "R": O("blocker", "blocker_0403_f")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_b", "B-R1"), key("key_f", "F-R1"), rack("fulcrum_a", "fulcrum"), rack("fulcrum_b", "fulcrum")],
    [socket("SOC-0403-H1", "hinge", "B1", "L", 0), socket("SOC-0403-H2", "hinge", "F1", "L", 0)],
    [
        link("LNK-0403-1", "STR-0403-A", "A1", "STR-0403-D", "D1", "D-L1"),
        link("LNK-0403-2", "STR-0403-D", "D1", "STR-0403-E", "E1", "E-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "C1"})],
    [hazard("HZ-0403-WATER", "waterSeal", True), hazard("HZ-0403-FLOOR", "fragileFloor", True)],
    reveals=[f"STR-0403-{c}" for c in "ABCDEF"],
    paths=["bridge_0403_a", "bridge_0403_b", "bridge_0403_c", "bridge_0403_d", "bridge_0403_e", "bridge_0403_f"], fail=True,
    hint=[A_extract("key_a"), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0403-H1"), A_extract("key_b"),
          A_heave("cw_a", 1), A_pick("fulcrum_b"), A_place("fulcrum_b", "SOC-0403-H2"), A_extract("key_f")],
)

level(
    "LVL-04-04", "The First Garden", "Easy", "Relax", 5, 4, "MUS-006",
    ["STB-022"], [],
    [
        struct("STR-0404-A", "Garden Arch", [
            span("A1", 4, [S_key("A-L1", "L", "key_a"), S_fix("A-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0404_a"), "R": O("bridge", "bridge_0404_a")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0404-B", "Garden Terrace", [
            span("B1", 3, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0404_b"), "R": O("bridge", "bridge_0404_b")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0404-C", "Root Trestle", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0404_c"), "R": O("bridge", "bridge_0404_c")}, reveal=True)
        ], reveal=True),
        struct("STR-0404-D", "Hearth Lip", [
            span("D1", 4, [S_key("D-L1", "L", "key_d"), S_fix("D-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0404_d"), "R": O("bridge", "bridge_0404_d")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_a", "A-L1"), key("key_d", "D-L1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0404-H", "hinge", "D1", "R", 0)],
    [link("LNK-0404-1", "STR-0404-A", "A1", "STR-0404-B", "B1", "B-L1")],
    [cw("cw_a", [0, 1], {0: None, 1: "C1"})],
    reveals=["STR-0404-A", "STR-0404-B", "STR-0404-C", "STR-0404-D"],
    paths=["bridge_0404_a", "bridge_0404_b", "bridge_0404_c", "bridge_0404_d"],
    hint=[A_extract("key_a"), A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0404-H"), A_extract("key_d")],
)

level(
    "LVL-04-05", "The Last Buttress", "Expert", "Challenge", 8, 5, "MUS-006",
    ["STB-023"], [],
    [
        struct("STR-0405-A", "Buttress Trestle", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0405_a"), "R": O("bridge", "bridge_0405_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0405-B", "Second Buttress", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0405_b"), "R": O("blocker", "blocker_0405_b")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0405-C", "Third Buttress", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0405_c"), "R": O("bridge", "bridge_0405_c")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0405-D", "Fourth Buttress", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0405_d"), "R": O("blocker", "blocker_0405_d")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0405-E", "Fulcrum Span", [
            span("E1", 4, [S_fix("E-L1", "L", 2), S_key("E-R1", "R", "key_e")],
                 {"L": O("bridge", "bridge_0405_e"), "R": O("blocker", "blocker_0405_e")}, reveal=True)
        ], reveal=True),
        struct("STR-0405-F", "Linked Span", [
            span("F1", 4, [S_fix("F-L1", "L", 2), S_fix("F-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0405_f"), "R": O("bridge", "bridge_0405_f")}, reveal=True)
        ], reveal=True),
        struct("STR-0405-G", "Counterweight Span", [
            span("G1", 4, [S_fix("G-L1", "L", 2), S_fix("G-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0405_g"), "R": O("blocker", "blocker_0405_g")}, reveal=True)
        ], reveal=True),
        struct("STR-0405-H", "Keystone Span", [
            span("H1", 4, [S_key("H-L1", "L", "key_h"), S_fix("H-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0405_h"), "R": O("bridge", "bridge_0405_h")}, hinge="R", reveal=True)
        ], reveal=True),
    ],
    [key("key_e", "E-R1"), key("key_h", "H-L1"), rack("fulcrum_a", "fulcrum")],
    [socket("SOC-0405-H", "hinge", "E1", "L", 0)],
    [
        link("LNK-0405-1", "STR-0405-A", "A1", "STR-0405-B", "B1", "B-L1"),
        link("LNK-0405-2", "STR-0405-B", "B1", "STR-0405-C", "C1", "C-R1"),
        link("LNK-0405-3", "STR-0405-C", "C1", "STR-0405-D", "D1", "D-L1"),
        link("LNK-0405-4", "STR-0405-E", "E1", "STR-0405-F", "F1", "F-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"}), cw("cw_b", [0, 1], {0: None, 1: "G1"})],
    reveals=[f"STR-0405-{c}" for c in "ABCDEFGH"],
    paths=["bridge_0405_a", "bridge_0405_b", "bridge_0405_c", "bridge_0405_d", "bridge_0405_e", "bridge_0405_f", "bridge_0405_g", "bridge_0405_h"],
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0405-H"), A_extract("key_e"),
          A_heave("cw_b", 1), A_extract("key_h")],
)

level(
    "LVL-04-06", "The Last Foundation", "Expert", "Finale", 11, 6, "MUS-010",
    ["STB-024"], ["STB-028"],
    [
        struct("STR-0406-A", "Outer West Buttress", [
            span("A1", 3, [S_fix("A-L1", "L", 2), S_fix("A-R1", "R", 1)],
                 {"L": O("blocker", "blocker_0406_a"), "R": O("bridge", "bridge_0406_a")}, reveal=True)
        ], reveal=True),
        struct("STR-0406-B", "West Gallery", [
            span("B1", 4, [S_fix("B-L1", "L", 2), S_fix("B-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0406_b"), "R": O("blocker", "blocker_0406_b")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0406-C", "Lower Foundation Ring", [
            span("C1", 3, [S_fix("C-L1", "L", 2), S_fix("C-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0406_c"), "R": O("bridge", "bridge_0406_c")}, hinge="R", reveal=True)
        ], reveal=True),
        struct("STR-0406-D", "Upper Foundation Ring", [
            span("D1", 3, [S_fix("D-L1", "L", 2), S_fix("D-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0406_d"), "R": O("blocker", "blocker_0406_d")}, hinge="L", reveal=True)
        ], reveal=True),
        struct("STR-0406-E", "Keystone Gallery", [
            span("E1", 4, [S_fix("E-L1", "L", 2), S_key("E-R1", "R", "key_e")],
                 {"L": O("bridge", "bridge_0406_e"), "R": O("blocker", "blocker_0406_e")}, reveal=True)
        ], reveal=True),
        struct("STR-0406-F", "Foundation Core Cap", [
            span("F1", 5, [S_fix("F-L1", "L", 3), S_fix("F-R1", "R", 2)],
                 {"L": O("blocker", "blocker_0406_f"), "R": O("bridge", "bridge_0406_f")}, reveal=True)
        ], reveal=True),
        struct("STR-0406-G", "Counterweight Anchor", [
            span("G1", 4, [S_fix("G-L1", "L", 2), S_fix("G-R1", "R", 2)],
                 {"L": O("bridge", "bridge_0406_g"), "R": O("blocker", "blocker_0406_g")}, reveal=True)
        ], reveal=True),
        struct("STR-0406-H", "Core Lip", [
            span("H1", 4, [S_fix("H-L1", "L", 2), S_key("H-R1", "R", "key_h")],
                 {"L": O("bridge", "bridge_0406_h"), "R": O("blocker", "blocker_0406_h")}, reveal=True)
        ], reveal=True),
    ],
    [key("key_e", "E-R1"), key("key_h", "H-R1"), rack("fulcrum_a", "fulcrum"), rack("fulcrum_b", "fulcrum")],
    [socket("SOC-0406-H1", "hinge", "E1", "L", 0), socket("SOC-0406-H2", "hinge", "H1", "L", 0)],
    [
        link("LNK-0406-1", "STR-0406-A", "A1", "STR-0406-B", "B1", "B-L1"),
        link("LNK-0406-2", "STR-0406-B", "B1", "STR-0406-C", "C1", "C-R1"),
        link("LNK-0406-3", "STR-0406-C", "C1", "STR-0406-D", "D1", "D-L1"),
        link("LNK-0406-4", "STR-0406-E", "E1", "STR-0406-F", "F1", "F-R1"),
    ],
    [cw("cw_a", [0, 1], {0: None, 1: "A1"}), cw("cw_b", [0, 1], {0: None, 1: "G1"})],
    reveals=[f"STR-0406-{c}" for c in "ABCDEFGH"],
    paths=["bridge_0406_a", "bridge_0406_b", "bridge_0406_c", "bridge_0406_d", "bridge_0406_e", "bridge_0406_f", "bridge_0406_g", "bridge_0406_h"],
    ending=True, fail=True,
    hint=[A_heave("cw_a", 1), A_pick("fulcrum_a"), A_place("fulcrum_a", "SOC-0406-H1"), A_extract("key_e"),
          A_heave("cw_b", 1), A_pick("fulcrum_b"), A_place("fulcrum_b", "SOC-0406-H2"), A_extract("key_h")],
)

ECHOES = {
    "LVL-01-01": ("The First Stone", "A palm-sized pebble hums where the arch meets the floor. Chisel marks on its underside match the seam glowing in Ruin's chest: it was cut from the same quarry, long before the city learned to fall."),
    "LVL-01-02": ("Hinge Law", "A builder's note is scratched into the pivot: 'A gate should know which way it opens.' The hinge is older than the wall and has been turned many times."),
    "LVL-01-03": ("Coupler Song", "The chain coupler is wrapped with a faded blue cord. When one pillar leans, the cord tightens and sings a single low note to warn the span above."),
    "LVL-01-04": ("Listeners' Guild", "The Listening Arch was built by masons who tested every room by sound. They left a brace socket at every gallery so a falling arch would never take a quiet place with it."),
    "LVL-01-05": ("Weight Ledger", "A tally on the trestle counts counterweights by the season. The numbers grow larger each generation, then stop at a line that simply reads: 'Enough.'"),
    "LVL-01-06": ("Grove Ledger", "Roots thread through the tower's foundation. The forest did not grow here by accident; the first builders brought soil and seed down with them and braced the grove before they raised the city."),
    "LVL-02-01": ("Rootbound Gate", "The gate's roots are not eating the stone. They are holding the lintel together where an old crack runs through it, and they pull tighter when Ruin approaches."),
    "LVL-02-02": ("Sunken Rail", "A rail bed runs under the forest floor. The sleepers are carved with two sets of marks: one from the city above, one from the city below, meeting in the middle."),
    "LVL-02-03": ("Well Seals", "Each well seal is stamped with a handprint and a wave. The instructions are simple: 'Keep the low path dry. The lanterns below burn in the dark.'"),
    "LVL-02-04": ("Glimmer Grove", "Tiny moths rest on every warm stone. Wick's wings brighten as they pass. Somewhere below, a child's carved lantern hangs from a root, still glowing."),
    "LVL-02-05": ("Hanging Street", "Laundry lines still cross the street, though the cloth has turned to stone. Doorways are open. Chairs are pulled close around cold hearths."),
    "LVL-02-06": ("Mural Gallery", "The gallery walls show the same scene in six hands and six styles: people climbing down with tools while others hammer above. They are not fleeing. They are building."),
    "LVL-03-01": ("Sleepers' Junction", "The railway platform clock is stopped at an hour that does not exist. Beside it, a timetable lists one daily departure: 'Down, when the weight is too much.'"),
    "LVL-03-02": ("Tilted Carriage", "Inside the carriage, crates are packed with seed, cloth, tools and children's carvings. A luggage tag reads: 'For whoever wakes next.'"),
    "LVL-03-03": ("Words in the Wall", "The inscription lists the same law in four languages: 'We do not fall because we are broken. We fall so the next floor may stand.'"),
    "LVL-03-04": ("Echo Cistern", "The cistern is dry now. A ring of small handprints circles the basin at exactly the height of a child standing on tiptoe."),
    "LVL-03-05": ("Stair of Nine Pillars", "Nine pillars mark nine generations. Each carries a name and a single number: the load it was built to bear. The last is shaped and waiting for its number."),
    "LVL-03-06": ("Memory Loom", "Inside the Colossus, a loom sits whole in the dark. Its half-finished tapestry shows all four layers of the world woven into one cloth, with a small stone figure at the centre."),
    "LVL-04-01": ("Weight of the World", "The world's weight is not a punishment. It is a question the First Builders wrote into stone: how much can one floor carry, and who will choose to carry it?"),
    "LVL-04-02": ("Keystone Gallery", "A row of keystones rests in waiting sockets, each carved with a different hand. The builders never meant one person to hold the last foundation alone."),
    "LVL-04-03": ("Fault Line", "The fault is old, older than the city. The builders built around it, then over it, then hid it. The crack itself is quiet and patient."),
    "LVL-04-04": ("The First Garden", "The deepest chamber is not a vault. Warm light falls on moss, ferns and a shallow pool. The first builders did not build a prison beneath the world; they built a garden and asked their descendants to keep it safe."),
    "LVL-04-05": ("The Last Buttress", "The last buttress holds two things at once: the weight above and the garden below. Its stones are warm where the roots touch them, and cool where the city presses down."),
    "LVL-04-06": ("The Last Foundation", "The Foundation is a handshake between two generations. Hold it, and the layers remain as they are, safe and separate. Open it, and the garden rises to meet the sky. Both are ways of keeping faith."),
}
