#!/usr/bin/env python3
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
from modelproof_round2 import make_weights,manifest,attest
DATA=make_weights(); M=manifest(DATA)
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        routes={"/health":(200,{"status":"ok"}),"/manifest":(200,M),"/attest":(200,attest(DATA,M))}
        code,obj=routes.get(self.path,(404,{"error":"not found"}))
        body=json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(body)
    def log_message(self,*a): pass
if __name__=="__main__": HTTPServer(("0.0.0.0",8000),H).serve_forever()
