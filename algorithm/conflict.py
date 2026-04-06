def detect_conflicts(timetable):
    conflicts = []
    for i in range(len(timetable)):
        for j in range(i + 1, len(timetable)):
            a, b = timetable[i], timetable[j]
            same_slot = a["day"] == b["day"] and a["period"] == b["period"]
            if same_slot:
                if a["room"] == b["room"]:
                    conflicts.append({
                        "type": "Room Clash",
                        "slot": f"{a['day']} Period {a['period']}",
                        "room": a["room"],
                        "subjects": [a["subject"], b["subject"]]
                    })
                if a["faculty"] == b["faculty"]:
                    conflicts.append({
                        "type": "Faculty Overlap",
                        "slot": f"{a['day']} Period {a['period']}",
                        "faculty": a["faculty"],
                        "subjects": [a["subject"], b["subject"]]
                    })
    return conflicts