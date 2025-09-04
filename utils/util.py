import json

class Utils:
    def __init__(self):
        self.config = self.load_config()
    
    def load_config(self):
        with open('config.json','r',encoding='utf-8') as f:
            return json.load(f)