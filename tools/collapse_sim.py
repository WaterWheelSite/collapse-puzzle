"""Reference structural collapse simulator and level validator for Collapse Puzzle.

This mirrors the deterministic domain rules in simulation.md for authoring/CI replay.
It is a Python verification model, not runtime game code.
"""
from __future__ import annotations

import hashlib
import json

MAX_STRUCTURES = 8
MAX_SPANS = 16
MAX_SOCKETS = 8
MAX_COUNTERWEIGHTS = 4
MAX_HAZARDS = 2
MAX_LINKS = 8
MAX_CHAIN_DEPTH = 4
PARAM_CW_WEIGHT = 3

VALID_TIERS = {"Tutorial", "Easy", "Medium", "Hard", "Expert"}
VALID_TYPES = {"Tutorial", "Standard", "Relax", "Challenge", "Story", "Finale"}
VALID_RESULTS = {"bridge", "platform", "rubble", "blocker"}
VALID_ACCEPTS = {"key", "brace", "hinge"}
VALID_HAZARDS = {"waterSeal", "crawlerNest", "fragileFloor"}


class SimError(Exception):
    pass


class CollapseSim:
    def __init__(self, level: dict):
        self.level = level
        self.structures = {s["id"]: s for s in level["structures"]}
        self.spans = {}
        self.span_struct = {}
        self.supports = {}
        self.support_span = {}
        for st in level["structures"]:
            for sp in st["spans"]:
                if sp["id"] in self.spans:
                    raise SimError(f"duplicate span id {sp['id']}")
                self.spans[sp["id"]] = sp
                self.span_struct[sp["id"]] = st["id"]
                for sup in sp["supports"]:
                    if sup["id"] in self.supports:
                        raise SimError(f"duplicate support id {sup['id']}")
                    self.supports[sup["id"]] = sup
                    self.support_span[sup["id"]] = sp["id"]
        self.sockets = {s["id"]: s for s in level["sockets"]}
        self.objects = {o["id"]: o for o in level["objects"]}
        self.cws = {c["id"]: c for c in level.get("counterweights", [])}
        self.hazards = {h["id"]: h for h in level.get("hazards", [])}
        self.links_by_span: dict[str, list[dict]] = {}
        for ln in level.get("chainLinks", []):
            self.links_by_span.setdefault(ln["parentSpanId"], []).append(ln)

        self.present_supports = {sid: {sup["id"] for sup in sp["supports"]} for sid, sp in self.spans.items()}
        self.hinges = {sid: sp.get("hingeSide") for sid, sp in self.spans.items()}
        self.socket_occ = {sid: None for sid in self.sockets}
        self.obj_loc: dict[str, tuple[str, str | None]] = {}
        for o in level["objects"]:
            if o["kind"] == "keyStone":
                self.obj_loc[o["id"]] = ("support", o["supportId"])
            else:
                self.obj_loc[o["id"]] = ("rack", None)
        self.cw_slots = {c["id"]: c["startSlot"] for c in level.get("counterweights", [])}
        self.carried = None
        self.failed: dict[str, str] = {}
        self.failed_order: list[str] = []
        self.revealed: set[str] = set()
        self.paths: set[str] = set()
        self.links_fired: set[str] = set()
        self.hazards_released: set[str] = set()
        self.action_count = 0
        self.action_log: list[dict] = []

    # ------------------------------------------------------------ capacity / load
    def occupied_capacity_sockets(self, span_id: str):
        out = []
        for sid in sorted(self.sockets):
            sock = self.sockets[sid]
            if sock["targetSpanId"] == span_id and self.socket_occ[sid] is not None and sock["accepts"] in ("key", "brace"):
                out.append((sid, sock))
        return out

    def side_caps(self, span_id: str) -> tuple[int, int]:
        left = right = 0
        for sup_id in sorted(self.present_supports[span_id]):
            sup = self.supports[sup_id]
            if sup["side"] == "L":
                left += sup["capacity"]
            else:
                right += sup["capacity"]
        for _sid, sock in self.occupied_capacity_sockets(span_id):
            if sock["side"] == "L":
                left += sock["capacity"]
            else:
                right += sock["capacity"]
        return left, right

    def side_counts_and_ids(self, span_id: str):
        left = right = 0
        ids: list[tuple[str, str]] = []
        for sup_id in sorted(self.present_supports[span_id]):
            sup = self.supports[sup_id]
            if sup["side"] == "L":
                left += 1
            else:
                right += 1
            ids.append((sup_id, sup["side"]))
        for sid, sock in self.occupied_capacity_sockets(span_id):
            if sock["side"] == "L":
                left += 1
            else:
                right += 1
            ids.append((sid, sock["side"]))
        ids.sort(key=lambda x: x[0])
        return left, right, ids

    def span_load(self, span_id: str, seen=None) -> int:
        seen = set() if seen is None else seen
        if span_id in seen:
            raise SimError(f"childSpanIds cycle at {span_id}")
        seen.add(span_id)
        sp = self.spans[span_id]
        total = sp["selfWeight"] + sp.get("fixedExtraLoad", 0)
        for cid in sorted(self.cws):
            c = self.cws[cid]
            if c["loads"].get(str(self.cw_slots[cid])) == span_id:
                total += c["weight"]
        for child in sp.get("childSpanIds", []):
            total += self.span_load(child, seen)
        return min(99, max(0, total))

    def critical_supports(self, span_id: str) -> list[str]:
        sp = self.spans[span_id]
        cap = sum(self.side_caps(span_id))
        load = self.span_load(span_id)
        return sorted(sup["id"] for sup in sp["supports"] if sup["id"] in self.present_supports[span_id] and cap - sup["capacity"] < load)

    def state_hash(self) -> str:
        state = {
            "levelId": self.level["id"],
            "presentSupports": {k: sorted(v) for k, v in sorted(self.present_supports.items())},
            "hinges": {k: self.hinges[k] for k in sorted(self.hinges)},
            "sockets": {k: self.socket_occ[k] for k in sorted(self.socket_occ)},
            "carried": self.carried,
            "cwSlots": {k: self.cw_slots[k] for k in sorted(self.cw_slots)},
            "failed": {k: self.failed[k] for k in sorted(self.failed)},
            "revealed": sorted(self.revealed),
            "paths": sorted(self.paths),
            "linksFired": sorted(self.links_fired),
            "hazardsReleased": sorted(self.hazards_released),
            "actionCount": self.action_count,
        }
        blob = json.dumps(state, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(blob).hexdigest()

    # ------------------------------------------------------------ collapse
    def _compute_new_failures(self, pending_lost: dict[str, list[tuple[str, int]]]) -> dict[str, str]:
        newly = {}
        for span_id in sorted(self.spans):
            if span_id in self.failed:
                continue
            left_cap, right_cap = self.side_caps(span_id)
            cap = left_cap + right_cap
            load = self.span_load(span_id)
            if cap >= load:
                continue
            hinge = self.hinges.get(span_id)
            if hinge in ("L", "R"):
                side = hinge
            elif pending_lost.get(span_id):
                lost = pending_lost[span_id]
                lost_l = sum(c for s, c in lost if s == "L")
                lost_r = sum(c for s, c in lost if s == "R")
                side = "L" if lost_l >= lost_r else "R"
            else:
                lc, rc, ids = self.side_counts_and_ids(span_id)
                if lc < rc:
                    side = "L"
                elif rc < lc:
                    side = "R"
                elif left_cap < right_cap:
                    side = "L"
                elif right_cap < left_cap:
                    side = "R"
                else:
                    side = ids[0][1] if ids else "L"
            newly[span_id] = side
        return newly

    def _apply_failures(self, newly: dict[str, str]) -> list[dict]:
        links = []
        for span_id in sorted(newly):
            side = newly[span_id]
            self.failed[span_id] = side
            self.failed_order.append(span_id)
            st_id = self.span_struct[span_id]
            st = self.structures[st_id]
            if st.get("revealCapId"):
                self.revealed.add(st_id)
            outcome = self.spans[span_id]["outcomes"][side]
            self.paths.add(outcome["landingSlot"])
            if outcome.get("hazardLink"):
                self.hazards_released.add(outcome["hazardLink"])
            for ln in self.links_by_span.get(span_id, []):
                links.append(ln)
        return sorted(links, key=lambda x: x["id"])

    def _resolve_collapse(self, initial_lost: dict[str, list[tuple[str, int]]]):
        pending = initial_lost
        for wave in range(1, MAX_CHAIN_DEPTH + 1):
            newly = self._compute_new_failures(pending)
            if not newly:
                break
            links = self._apply_failures(newly)
            if wave == MAX_CHAIN_DEPTH:
                break
            next_lost: dict[str, list[tuple[str, int]]] = {}
            for ln in links:
                tspan = ln["targetSpanId"]
                sup_id = ln["loseSupportId"]
                if tspan in self.failed:
                    continue
                if sup_id not in self.present_supports.get(tspan, set()):
                    continue
                sup = self.supports[sup_id]
                self.present_supports[tspan].remove(sup_id)
                self.links_fired.add(ln["id"])
                next_lost.setdefault(tspan, []).append((sup["side"], sup["capacity"]))
            pending = next_lost

    # ------------------------------------------------------------ actions
    def perform(self, action: dict):
        kind = action["action"]
        if kind == "pickup":
            oid = action["object"]
            if oid not in self.objects:
                raise SimError(f"pickup unknown object {oid}")
            if self.carried is not None:
                raise SimError(f"pickup while carrying {self.carried}")
            if self.obj_loc[oid] not in (("rack", None), ("ground", None)):
                raise SimError(f"pickup object {oid} not on rack/ground ({self.obj_loc[oid]})")
            self.obj_loc[oid] = ("carried", None)
            self.carried = oid
            self.action_log.append({"action": "pickup", "object": oid})
            return
        if kind == "extract":
            oid = action["object"]
            if oid not in self.objects or self.objects[oid]["kind"] != "keyStone":
                raise SimError(f"extract unknown key {oid}")
            loc, sup_id = self.obj_loc[oid]
            if loc != "support" or sup_id not in self.supports:
                raise SimError(f"key {oid} is not on a support")
            span_id = self.support_span[sup_id]
            if sup_id not in self.present_supports[span_id]:
                raise SimError(f"support {sup_id} already absent")
            sup = self.supports[sup_id]
            self.present_supports[span_id].remove(sup_id)
            self.obj_loc[oid] = ("ground", None)
            self.action_count += 1
            self.action_log.append(dict(action))
            self._resolve_collapse({span_id: [(sup["side"], sup["capacity"])]})
            return
        if kind == "place":
            oid, sid = action["object"], action["socket"]
            if oid not in self.objects:
                raise SimError(f"place unknown object {oid}")
            if self.carried != oid:
                raise SimError(f"place {oid} but carrying {self.carried}")
            if sid not in self.sockets:
                raise SimError(f"unknown socket {sid}")
            sock = self.sockets[sid]
            if self.socket_occ[sid] is not None:
                raise SimError(f"socket {sid} already occupied")
            want = {"keyStone": "key", "brace": "brace", "fulcrum": "hinge"}[self.objects[oid]["kind"]]
            if sock["accepts"] != want:
                raise SimError(f"socket {sid} accepts {sock['accepts']}, object is {want}")
            self.socket_occ[sid] = oid
            self.obj_loc[oid] = ("socket", sid)
            self.carried = None
            if sock["accepts"] == "hinge":
                self.hinges[sock["targetSpanId"]] = sock["side"]
            self.action_count += 1
            self.action_log.append(dict(action))
            self._resolve_collapse({})
            return
        if kind == "heave":
            cid, to_slot = action["object"], action["toSlot"]
            if cid not in self.cws:
                raise SimError(f"unknown counterweight {cid}")
            c = self.cws[cid]
            cur = self.cw_slots[cid]
            if to_slot not in c["slotIndices"] or abs(to_slot - cur) != 1:
                raise SimError(f"invalid heave {cid}: {cur} -> {to_slot}")
            self.cw_slots[cid] = to_slot
            self.action_count += 1
            self.action_log.append(dict(action))
            self._resolve_collapse({})
            return
        raise SimError(f"unknown action {kind}")

    # ------------------------------------------------------------ results
    def result(self) -> dict:
        goals = self.level["goals"]
        revealed_ok = all(s in self.revealed for s in goals["requiredReveals"])
        paths_ok = all(p in self.paths for p in goals["requiredPaths"])
        route_hazards = [h for h in sorted(self.hazards_released) if self.hazards.get(h, {}).get("routeBlocking")]
        hazard_fail = bool(route_hazards) and bool(self.level.get("failEnabled"))
        solved = revealed_ok and paths_ok and not hazard_fail
        steward = self.level.get("stewardGoal")
        steward_preserved = None
        if steward:
            target = steward["targetStructureId"]
            target_spans = [sp["id"] for sp in self.structures[target]["spans"]]
            steward_preserved = all(sp not in self.failed for sp in target_spans)
        return {
            "solved": solved,
            "revealed_ok": revealed_ok,
            "paths_ok": paths_ok,
            "hazard_fail": hazard_fail,
            "route_hazards": route_hazards,
            "action_count": self.action_count,
            "failed": dict(self.failed),
            "failed_order": list(self.failed_order),
            "revealed": sorted(self.revealed),
            "paths": sorted(self.paths),
            "links_fired": sorted(self.links_fired),
            "hazards_released": sorted(self.hazards_released),
            "steward_preserved": steward_preserved,
            "state_hash": self.state_hash(),
        }


def replay(level: dict, actions: list[dict], skip_indices: set[int] | None = None) -> dict:
    sim = CollapseSim(level)
    skip_indices = skip_indices or set()
    for i, action in enumerate(actions):
        if i in skip_indices:
            continue
        sim.perform(action)
    return sim.result()


def reference_action_count(actions: list[dict]) -> int:
    return sum(1 for a in actions if a["action"] in ("extract", "place", "heave"))


def validate_level(level: dict) -> list[str]:
    errs: list[str] = []
    required_top = ["schema", "id", "chapter", "index", "titleKey", "title", "tier", "type", "estimatedMinutes",
                    "parActions", "failEnabled", "hazardsEnabled", "music", "storyBefore", "storyAfter", "echoTablet",
                    "archiveEntry", "stewardGoal", "endingChoice", "structures", "objects", "sockets", "chainLinks",
                    "counterweights", "hazards", "goals", "hintSolution"]
    for k in required_top:
        if k not in level:
            errs.append(f"{level.get('id', '?')}: missing top-level field {k}")
    if errs:
        return errs
    if level["schema"] != "collapse-level/1":
        errs.append(f"{level['id']}: schema must be collapse-level/1")
    lid = level["id"]
    if lid not in {f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)}:
        errs.append(f"{lid}: invalid level id")
    if level["tier"] not in VALID_TIERS:
        errs.append(f"{lid}: invalid tier {level['tier']}")
    if level["type"] not in VALID_TYPES:
        errs.append(f"{lid}: invalid type {level['type']}")
    if not (1 <= level["estimatedMinutes"] <= 20):
        errs.append(f"{lid}: estimatedMinutes out of range")
    if level["type"] in ("Tutorial", "Relax") and level["failEnabled"]:
        errs.append(f"{lid}: {level['type']} level must have failEnabled=false")
    if level["type"] in ("Tutorial", "Relax") and level["hazards"]:
        errs.append(f"{lid}: {level['type']} level must not have hazards")
    if level["endingChoice"] != (lid == "LVL-04-06"):
        errs.append(f"{lid}: endingChoice must be true only for LVL-04-06")
    if not level["hazardsEnabled"] == bool(level["hazards"]):
        errs.append(f"{lid}: hazardsEnabled mismatch")
    if not (isinstance(level["music"], str) and level["music"].startswith("MUS-")):
        errs.append(f"{lid}: invalid music id")

    structs = level["structures"]
    if not (1 <= len(structs) <= MAX_STRUCTURES):
        errs.append(f"{lid}: structures count {len(structs)} outside 1..{MAX_STRUCTURES}")
    struct_ids = [s["id"] for s in structs]
    if len(set(struct_ids)) != len(struct_ids):
        errs.append(f"{lid}: duplicate structure ids")
    struct_map = {s["id"]: s for s in structs}
    spans = {}
    span_struct = {}
    for st in structs:
        if not st.get("spans"):
            errs.append(f"{lid}: structure {st['id']} has no spans")
        for sp in st["spans"]:
            if sp["id"] in spans:
                errs.append(f"{lid}: duplicate span id {sp['id']} (span ids must be unique across the level)")
            spans[sp["id"]] = sp
            span_struct[sp["id"]] = st["id"]
            if not (2 <= sp["selfWeight"] <= 5):
                errs.append(f"{lid}: span {sp['id']} selfWeight out of range")
            if not (0 <= sp.get("fixedExtraLoad", 0) <= 3):
                errs.append(f"{lid}: span {sp['id']} fixedExtraLoad out of range")
            if sp.get("hingeSide") not in (None, "L", "R"):
                errs.append(f"{lid}: span {sp['id']} invalid hingeSide")
            support_ids = [x["id"] for x in sp["supports"]]
            if len(set(support_ids)) != len(support_ids):
                errs.append(f"{lid}: duplicate support id in span {sp['id']}")
            if not sp["supports"]:
                errs.append(f"{lid}: span {sp['id']} has no supports")
            for sup in sp["supports"]:
                if sup["side"] not in ("L", "R"):
                    errs.append(f"{lid}: support {sup['id']} invalid side")
                if sup["kind"] not in ("fixedPillar", "keyStone"):
                    errs.append(f"{lid}: support {sup['id']} invalid kind")
                if not (1 <= sup["capacity"] <= 4):
                    errs.append(f"{lid}: support {sup['id']} capacity out of range")
                if sup["kind"] == "keyStone":
                    if sup["capacity"] != 2 or not sup.get("objectId"):
                        errs.append(f"{lid}: key support {sup['id']} must have capacity 2 and objectId")
                elif sup.get("objectId"):
                    errs.append(f"{lid}: fixed support {sup['id']} must not have objectId")
            outcomes = sp.get("outcomes", {})
            if set(outcomes.keys()) != {"L", "R"}:
                errs.append(f"{lid}: span {sp['id']} must define L and R outcomes")
            for side, oc in outcomes.items():
                if oc.get("result") not in VALID_RESULTS:
                    errs.append(f"{lid}: span {sp['id']} side {side} invalid outcome result")
                if not oc.get("landingSlot"):
                    errs.append(f"{lid}: span {sp['id']} side {side} missing landingSlot")
                if oc.get("hazardLink") and oc["hazardLink"] not in {h["id"] for h in level["hazards"]}:
                    errs.append(f"{lid}: span {sp['id']} side {side} unknown hazard {oc['hazardLink']}")
    if len(spans) > MAX_SPANS:
        errs.append(f"{lid}: span count {len(spans)} exceeds {MAX_SPANS}")
    # child spans
    for sp in spans.values():
        for ch in sp.get("childSpanIds", []):
            if ch not in spans:
                errs.append(f"{lid}: span {sp['id']} unknown child {ch}")
            if ch == sp["id"]:
                errs.append(f"{lid}: span {sp['id']} is its own child")
    # objects
    objects = {}
    for o in level["objects"]:
        if o["id"] in objects:
            errs.append(f"{lid}: duplicate object id {o['id']}")
        objects[o["id"]] = o
        if o["kind"] not in ("keyStone", "brace", "fulcrum"):
            errs.append(f"{lid}: object {o['id']} invalid kind")
        if o["kind"] == "keyStone":
            if o.get("location") != "support" or o.get("supportId") not in {x["id"] for sp in spans.values() for x in sp["supports"]}:
                errs.append(f"{lid}: key object {o['id']} must reference an existing support")
            else:
                for sp in spans.values():
                    for sup in sp["supports"]:
                        if sup["id"] == o["supportId"]:
                            if sup["kind"] != "keyStone" or sup.get("objectId") != o["id"]:
                                errs.append(f"{lid}: support {sup['id']} and key object {o['id']} do not match")
        else:
            if o.get("location") != "rack":
                errs.append(f"{lid}: non-key object {o['id']} must start on a rack")
    # supports referencing key objects
    for sp in spans.values():
        for sup in sp["supports"]:
            if sup["kind"] == "keyStone" and sup.get("objectId") not in objects:
                errs.append(f"{lid}: support {sup['id']} references unknown key object {sup.get('objectId')}")
            if sup["kind"] == "keyStone" and objects.get(sup.get("objectId"), {}).get("supportId") != sup["id"]:
                errs.append(f"{lid}: key object/support mismatch at {sup['id']}")
    # sockets
    sockets = {}
    if len(level["sockets"]) > MAX_SOCKETS:
        errs.append(f"{lid}: too many sockets")
    for s in level["sockets"]:
        if s["id"] in sockets:
            errs.append(f"{lid}: duplicate socket id {s['id']}")
        sockets[s["id"]] = s
        if s["accepts"] not in VALID_ACCEPTS:
            errs.append(f"{lid}: socket {s['id']} invalid accepts")
        if s["targetSpanId"] not in spans:
            errs.append(f"{lid}: socket {s['id']} unknown target span")
        else:
            if s["side"] not in ("L", "R"):
                errs.append(f"{lid}: socket {s['id']} invalid side")
            if s["accepts"] in ("key", "brace") and s.get("capacity") != 2:
                errs.append(f"{lid}: socket {s['id']} must have capacity 2")
            if s["accepts"] == "hinge":
                if s.get("capacity") != 0:
                    errs.append(f"{lid}: hinge socket {s['id']} capacity must be 0")
                if spans[s["targetSpanId"]].get("hingeSide") is not None:
                    errs.append(f"{lid}: hinge socket {s['id']} targets a span with a fixed hinge")
    # counterweights
    cws = {}
    if len(level["counterweights"]) > MAX_COUNTERWEIGHTS:
        errs.append(f"{lid}: too many counterweights")
    for c in level["counterweights"]:
        if c["id"] in cws:
            errs.append(f"{lid}: duplicate counterweight id {c['id']}")
        cws[c["id"]] = c
        if c.get("weight") != PARAM_CW_WEIGHT:
            errs.append(f"{lid}: counterweight {c['id']} weight must be {PARAM_CW_WEIGHT}")
        slots = c.get("slotIndices", [])
        if len(slots) < 2 or len(set(slots)) != len(slots) or c.get("startSlot") not in slots:
            errs.append(f"{lid}: counterweight {c['id']} invalid slots/startSlot")
        loads = c.get("loads", {})
        for k, v in loads.items():
            if int(k) not in slots:
                errs.append(f"{lid}: counterweight {c['id']} load key {k} not in slots")
            if v is not None and v not in spans:
                errs.append(f"{lid}: counterweight {c['id']} loads unknown span {v}")
        if str(c.get("startSlot")) not in loads:
            errs.append(f"{lid}: counterweight {c['id']} missing load entry for startSlot")
    # chain links + acyclicity/depth
    link_ids = []
    link_from = {}
    for ln in level["chainLinks"]:
        link_ids.append(ln["id"])
        ps, ts = ln["parentSpanId"], ln["targetSpanId"]
        if ps not in spans or ts not in spans:
            errs.append(f"{lid}: link {ln['id']} references unknown span")
            continue
        if span_struct[ps] != ln["parentStructureId"]:
            errs.append(f"{lid}: link {ln['id']} parentStructureId mismatch")
        if span_struct[ts] != ln["targetStructureId"]:
            errs.append(f"{lid}: link {ln['id']} targetStructureId mismatch")
        target_sup = next((x for x in spans[ts]["supports"] if x["id"] == ln["loseSupportId"]), None)
        if target_sup is None:
            errs.append(f"{lid}: link {ln['id']} target support {ln['loseSupportId']} not on span {ts}")
        elif target_sup["kind"] != "fixedPillar":
            errs.append(f"{lid}: link {ln['id']} may only shear fixedPillar supports")
        link_from.setdefault(ps, []).append(ts)
    if len(link_ids) != len(set(link_ids)):
        errs.append(f"{lid}: duplicate chain link ids")
    if len(link_ids) > MAX_LINKS:
        errs.append(f"{lid}: too many chain links")
    # cycle + depth
    memo: dict[str, int] = {}
    visiting = set()

    def depth(node):
        if node in memo:
            return memo[node]
        if node in visiting:
            errs.append(f"{lid}: chain link cycle at {node}")
            return 99
        visiting.add(node)
        best = 1
        for nxt in link_from.get(node, []):
            best = max(best, 1 + depth(nxt))
        visiting.discard(node)
        memo[node] = best
        return best

    for node in sorted(spans):
        if depth(node) > MAX_CHAIN_DEPTH:
            errs.append(f"{lid}: chain depth from {node} exceeds {MAX_CHAIN_DEPTH}")
    # hazards
    hazards = {}
    if len(level["hazards"]) > MAX_HAZARDS:
        errs.append(f"{lid}: too many hazards")
    for h in level["hazards"]:
        if h["id"] in hazards:
            errs.append(f"{lid}: duplicate hazard id {h['id']}")
        hazards[h["id"]] = h
        if h["kind"] not in VALID_HAZARDS:
            errs.append(f"{lid}: hazard {h['id']} invalid kind")
        if not isinstance(h.get("routeBlocking"), bool):
            errs.append(f"{lid}: hazard {h['id']} routeBlocking must be bool")
    # goals
    goals = level["goals"]
    for rid in goals.get("requiredReveals", []):
        if rid not in struct_map or not struct_map[rid].get("revealCapId"):
            errs.append(f"{lid}: goal reveal {rid} missing or has no reveal cap")
    all_slots = {oc["landingSlot"] for sp in spans.values() for oc in sp["outcomes"].values()}
    for pid in goals.get("requiredPaths", []):
        if pid not in all_slots:
            errs.append(f"{lid}: goal path {pid} is not an authored landing slot")
    if not goals.get("requiredReveals") and not goals.get("requiredPaths"):
        errs.append(f"{lid}: goals empty")
    # steward
    steward = level.get("stewardGoal")
    if steward:
        if steward["targetStructureId"] not in struct_map:
            errs.append(f"{lid}: steward unknown target structure")
        if steward["braceObjectId"] not in objects or objects[steward["braceObjectId"]]["kind"] != "brace":
            errs.append(f"{lid}: steward brace object invalid")
        if steward["socketId"] not in sockets or sockets[steward["socketId"]]["accepts"] != "brace":
            errs.append(f"{lid}: steward socket invalid")
        if sockets.get(steward["socketId"], {}).get("targetSpanId") not in [sp["id"] for sp in struct_map.get(steward["targetStructureId"], {}).get("spans", [])]:
            errs.append(f"{lid}: steward socket must target a span of the steward structure")
    # initial stability + built-in scenario
    sim = CollapseSim(level)
    for sid in sorted(spans):
        cap = sum(sim.side_caps(sid))
        load = sim.span_load(sid)
        if cap < load:
            errs.append(f"{lid}: initial span {sid} unstable (cap {cap} < load {load})")
    # hint solution
    hint = level["hintSolution"]
    if not hint:
        errs.append(f"{lid}: hintSolution empty")
    else:
        try:
            res = replay(level, hint)
            if not res["solved"]:
                errs.append(f"{lid}: canonical solution does not solve: {res}")
            if res["action_count"] != reference_action_count(hint):
                errs.append(f"{lid}: canonical action count mismatch")
            if level["parActions"] < res["action_count"]:
                errs.append(f"{lid}: parActions {level['parActions']} < reference actions {res['action_count']}")
            if level["parActions"] != res["action_count"]:
                errs.append(f"{lid}: parActions {level['parActions']} != canonical reference actions {res['action_count']}")
            if res["failed"] and not any(sp["id"] in res["failed"] for sp in struct_map[goals["requiredReveals"][0]]["spans"]) and goals.get("requiredReveals"):
                # not an error by itself; just info
                pass
            if steward:
                if not res["steward_preserved"]:
                    errs.append(f"{lid}: canonical solution does not preserve steward target {steward['targetStructureId']}")
                # counterfactual: skip both picking up and placing the steward brace
                skip = {i for i, a in enumerate(hint) if a.get("object") == steward["braceObjectId"] and a["action"] in ("pickup", "place")}
                if not skip:
                    errs.append(f"{lid}: canonical solution never places steward brace {steward['braceObjectId']}")
                else:
                    cf = replay(level, hint, skip_indices=skip)
                    if cf["steward_preserved"]:
                        errs.append(f"{lid}: steward target survives even without the steward brace (optional goal is not meaningful)")
        except SimError as e:
            errs.append(f"{lid}: canonical replay error: {e}")
    return errs
