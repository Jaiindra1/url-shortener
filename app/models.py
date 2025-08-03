# TODO: Implement your data models here
# Consider what data structures you'll need for:
# - Storing URL mappings
# - Tracking click counts
# - Managing URL metadata


from datetime import datetime
import threading

class URLStore:
    def __init__(self):
        self.data = {}
        self.lock = threading.Lock()

    def add(self, code, original_url):
        with self.lock:
            self.data[code] = {
                "url": original_url,
                "clicks": 0,
                "created_at": datetime.utcnow()
            }

    def get(self, code):
        return self.data.get(code)

    def increment_clicks(self, code):
        with self.lock:
            if code in self.data:
                self.data[code]["clicks"] += 1

    def get_stats(self, code):
        return self.data.get(code)

url_store = URLStore()
