from storage import Storage
from datetime import datetime

class ArchiveManager:
    def __init__(self):
        self.active_storage = Storage("data/active_assessments.json")
        self.archive_storage = Storage("data/archived_assessments.json")

    def add_assessment(self, name, score):
        data = self.active_storage.read()
        record = {
            "id": len(data) + 1,
            "name": name,
            "score": score,
            "status": "completed",
            "date": str(datetime.now())
        }
        data.append(record)
        self.active_storage.write(data)
        print("✔ Assessment added successfully")

    def archive_completed(self):
        active = self.active_storage.read()
        archived = self.archive_storage.read()

        completed = [a for a in active if a["status"] == "completed"]
        remaining = [a for a in active if a["status"] != "completed"]

        archived.extend(completed)

        self.archive_storage.write(archived)
        self.active_storage.write(remaining)

        print(f"✔ Archived {len(completed)} assessments")

    def view_archived(self):
        data = self.archive_storage.read()
        if not data:
            print("⚠ No archived assessments found")
            return

        for item in data:
            print(item)

    def search_archived(self, keyword):
        data = self.archive_storage.read()
        results = [a for a in data if keyword.lower() in a["name"].lower()]

        if not results:
            print("⚠ No matching records found")
            return

        for r in results:
            print(r)

    def generate_report(self):
        data = self.archive_storage.read()

        try:
            total = len(data)
            avg_score = sum([a["score"] for a in data]) / total if total else 0

            print("\n📊 ARCHIVE REPORT")
            print("----------------------")
            print(f"Total archived assessments: {total}")
            print(f"Average score: {avg_score:.2f}")

        except Exception as e:
            print("Error generating report:", str(e))