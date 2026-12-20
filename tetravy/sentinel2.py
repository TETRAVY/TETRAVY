"""Tetravy Sentinel 2.0 development sensor: local, read-only Windows event analysis."""
import collections
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import secrets
import subprocess
import threading
import xml.etree.ElementTree as ET
from tetravy.core import data_dir

VERSION = "2.0-dev"
POLL_SECONDS = 30
LOOKBACK_MS = 180000
MAX_EVENTS = 500
NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}
CHANNELS = {
    "Security": (4625, 4624, 4720, 4732, 1102),
    "System": (7045,),
    "Microsoft-Windows-Sysmon/Operational": (1, 3, 13, 4),
    "Microsoft-Windows-Windows Defender/Operational": (1116, 1117, 5001),
}
HELP = ("[SENTINEL 2] Typed commands: sentinel 2 start | stop | status | alerts | incidents | help. "
        "Read-only local sensor. No automatic containment, no external transfer. "
        "Missing evidence does not prove safety.")

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def parse_windows_xml(raw, channel):
    root = ET.fromstring(raw)
    elements = [root] if root.tag.endswith("}Event") else root.findall("e:Event", NS)
    result = []
    for node in elements:
        system = node.find("e:System", NS)
        if system is None:
            continue
        stamp = system.find("e:TimeCreated", NS)
        when = stamp.get("SystemTime", "") if stamp is not None else ""
        record = system.findtext("e:EventRecordID", "", NS)
        try:
            eid = int(system.findtext("e:EventID", "", NS))
            normalized = re.sub(r"(\.\d{6})\d+", r"\1", when).replace("Z", "+00:00")
            epoch = dt.datetime.fromisoformat(normalized).timestamp()
        except (ValueError, OverflowError):
            continue
        if not record or eid not in CHANNELS.get(channel, ()):
            continue
        fields = {x.get("Name", ""): (x.text or "") for x in node.findall("e:EventData/e:Data", NS)}
        result.append({"channel": channel, "id": eid, "record": record, "when": when,
                       "epoch": epoch, "data": fields})
    return result

def read_channel(channel):
    ids = " or ".join("EventID=" + str(x) for x in CHANNELS[channel])
    query = "*[System[(" + ids + ") and TimeCreated[timediff(@SystemTime) <= " + str(LOOKBACK_MS) + "]]]"
    exe = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "wevtutil.exe"
    proc = subprocess.run([str(exe), "qe", channel, "/q:" + query, "/rd:true",
                          "/c:" + str(MAX_EVENTS), "/f:xml", "/e:Events"],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10,
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), check=False)
    if proc.returncode:
        raise RuntimeError("event query failed (exit " + str(proc.returncode) + "); check permissions/channel")
    if not proc.stdout.strip():
        return []
    return parse_windows_xml(proc.stdout, channel)

class Detector:
    def __init__(self):
        self.salt = secrets.token_bytes(32)
        self.seen = collections.OrderedDict()
        self.buckets = collections.OrderedDict()
        self.alerts = collections.deque(maxlen=200)
        self.incidents = collections.deque(maxlen=100)
        self.last_emit = collections.OrderedDict()
        self.observed = 0
    def token(self, s):
        return hashlib.sha256(self.salt + str(s).casefold().encode()).hexdigest()[:12]
    def rate(self, key, ts, value, window=60):
        q = self.buckets.setdefault(key, collections.deque(maxlen=200))
        self.buckets.move_to_end(key)
        while len(self.buckets) > 1000:
            self.buckets.popitem(last=False)
        while q and q[0][0] < ts-window: q.popleft()
        q.append((ts, value))
        ordered=sorted(q,key=lambda x:x[0])
        q.clear();q.extend(ordered)
        return [x for x in q if ts-window<=x[0]<=ts]
    def emit(self, event, kind, severity, explanation, subject="", tactic="", recommendation="Review event in Windows Event Viewer."):
        ts = event["epoch"]
        dedup = (kind, subject)
        if ts - self.last_emit.get(dedup, -1e12) < 60:
            return
        self.last_emit[dedup] = ts
        self.last_emit.move_to_end(dedup)
        while len(self.last_emit)>1000: self.last_emit.popitem(last=False)
        row = {"timestamp":event["when"], "kind":kind, "severity":severity,
               "channel":event["channel"], "event_id":event["id"], "record_id":event["record"],
               "subject":subject, "tactic":tactic, "finding":explanation,
               "recommendation":recommendation}
        self.alerts.append(row)
        # Only correlate with an explicitly shared subject; do not treat unrelated host events as a chain.
        if subject:
            q = self.rate(("correlation", subject),ts,kind,300)
            kinds = sorted({x[1] for x in q})
            if len(kinds)>=2 and ts-self.last_emit.get(("incident",subject),-1e12)>=300:
                self.last_emit[("incident",subject)] = ts
                self.last_emit.move_to_end(("incident",subject))
                while len(self.last_emit)>1000: self.last_emit.popitem(last=False)
                self.incidents.append({"timestamp":event["when"],"subject":subject,"signals":kinds,
                    "finding":"Multiple distinct signals share a pseudonymous subject within five minutes; investigate, not confirmed compromise."})
    def ingest(self, events):
        for e in sorted(events,key=lambda x:x["epoch"]):
            identity=(e["channel"],e["record"],e["when"])
            if identity in self.seen: continue
            self.seen[identity]=None
            if len(self.seen)>10000: self.seen.popitem(last=False)
            self.observed+=1
            self.inspect(e)
    def inspect(self,e):
        d=e["data"]; eid=e["id"]; ts=e["epoch"]; c=e["channel"]
        if c=="Security":
            account=d.get("TargetUserName","").strip()
            domain=d.get("TargetDomainName","")
            source=d.get("IpAddress","")
            subject=self.token(domain+"|"+account+"|"+source) if account and source not in ("","-") else ""
            if eid==4625 and subject:
                q=self.rate(("fail",subject),ts,1,120)
                if len(q)>=5:
                    self.emit(e,"Repeated failed logons","medium","At least five failed logons for a shared account/source within two minutes.",subject,"Credential Access","Review authentication logs and account ownership.")
            elif eid==4624 and subject and d.get("LogonType") in ("3","10"):
                q=self.buckets.get(("fail",subject),())
                if sum(t>=ts-120 and t<=ts for t,_ in q)>=5:
                    self.emit(e,"Remote logon after failures","high","A network/remote logon followed repeated failures for the same account/source.",subject,"Lateral Movement","Verify the successful session with its owner.")
            elif eid in (4720,4732,1102):
                label={4720:"Account creation",4732:"Local group membership addition",1102:"Security log cleared"}[eid]
                self.emit(e,label,"high" if eid==1102 else "medium","Windows recorded "+label.lower()+". Confirm this was authorized.",tactic="Defense Impairment" if eid==1102 else "Persistence")
        elif c=="System" and eid==7045:
            self.emit(e,"Service installation","medium","Windows recorded a service installation. Legitimate software can cause this.",tactic="Persistence")
        elif c.endswith("Sysmon/Operational"):
            guid=d.get("ProcessGuid","")
            subject=self.token(guid) if guid else ""
            if eid==1:
                image=d.get("Image","").replace(chr(92),"/").rsplit("/",1)[-1].casefold()
                parent=d.get("ParentImage","").replace(chr(92),"/").rsplit("/",1)[-1].casefold()
                cmd=d.get("CommandLine","").casefold()
                if image in ("powershell.exe","pwsh.exe","cmd.exe","wscript.exe","cscript.exe") and parent in ("winword.exe","excel.exe","powerpnt.exe","outlook.exe"):
                    self.emit(e,"Office application launched shell","medium","An Office process created a shell or script interpreter; verify intent.",subject,"Execution")
                elif image in ("powershell.exe","pwsh.exe") and re.search(r"\s-(?:encodedcommand|enc)\s",cmd):
                    self.emit(e,"Encoded script invocation","medium","A PowerShell process used an encoded command parameter; inspect locally.",subject,"Execution")
            elif eid==3 and subject:
                if d.get("Initiated","").casefold()!="true":return
                dest=d.get("DestinationIp",""); port=d.get("DestinationPort","")
                if not dest or not port: return
                q=self.rate(("network",subject),ts,self.token(dest+"|"+port),60)
                if len({x[1] for x in q})>=15:
                    self.emit(e,"Unusual connection fan-out","medium","One process contacted at least 15 distinct destination/port pairs within one minute; may be normal.",subject,"Discovery","Review process and network activity.")
            elif eid==13:
                target=d.get("TargetObject","").casefold()
                if "\\currentversion\\run\\" in target or "\\currentversion\\runonce\\" in target:
                    self.emit(e,"Startup registry change","medium","A value changed under a Windows startup registry location.",subject,"Persistence")
            elif eid==4 and d.get("State","").casefold()=="stopped":
                self.emit(e,"Sysmon stopped","high","Sysmon reported a stopped state; monitoring coverage may be lost.",tactic="Defense Impairment")
        elif c.endswith("Windows Defender/Operational"):
            label={1116:"Defender detection",1117:"Defender remediation event",5001:"Real-time protection disabled"}[eid]
            self.emit(e,label,"high" if eid!=1117 else "medium","Windows Defender recorded "+label.lower()+". Verify current status in Windows Security.",tactic="Defense Impairment" if eid==5001 else "")

def storage_path():
    return data_dir() / "sentinel2" / "session.json"

class Sensor:
    def __init__(self,reader=read_channel,path=None):
        self.reader=reader; self.path=path or storage_path()
        self.lock=threading.RLock(); self.stop_event=threading.Event(); self.thread=None
        self.detector=Detector(); self.coverage={}; self.last_poll=None; self.storage_error=None
    def cycle(self):
        for channel in CHANNELS:
            if self.stop_event.is_set(): break
            try:
                rows=self.reader(channel)
                with self.lock:
                    self.detector.ingest(rows)
                    self.coverage[channel]="available; bounded query" if len(rows)<MAX_EVENTS else "LIMIT REACHED; possible missed events"
            except Exception as exc:
                with self.lock:
                    self.coverage[channel]="unavailable: "+type(exc).__name__
        with self.lock:
            self.last_poll=utc()
            payload={"version":VERSION,"last_poll":self.last_poll,"coverage":dict(self.coverage),
                     "observed":self.detector.observed,"alerts":list(self.detector.alerts),"incidents":list(self.detector.incidents)}
        try:
            self.path.parent.mkdir(parents=True,exist_ok=True)
            temp=self.path.with_suffix(".tmp")
            temp.write_text(json.dumps(payload,indent=2),encoding="utf-8")
            os.replace(temp,self.path)
            with self.lock: self.storage_error=None
        except OSError as err:
            with self.lock: self.storage_error=type(err).__name__
    def loop(self):
        while not self.stop_event.is_set():
            self.cycle()
            self.stop_event.wait(POLL_SECONDS)
    def report(self,action):
        with self.lock:
            alive=self.thread is not None and self.thread.is_alive()
            if action=="start":
                if platform.system()!="Windows":return "[SENTINEL 2] Windows required."
                if alive:return "[SENTINEL 2] Already running or stopping."
                self.detector=Detector();self.coverage={};self.last_poll=None;self.stop_event.clear()
                self.thread=threading.Thread(target=self.loop,daemon=True,name="TetravySentinel2")
                self.thread.start()
                return "[SENTINEL 2] Started read-only bounded event collection. Type sentinel 2 status."
            if action=="stop":
                self.stop_event.set()
                return "[SENTINEL 2] Stop requested; any current event query may finish."
            if action=="status":
                state="stopping" if alive and self.stop_event.is_set() else "running" if alive else "stopped"
                return ("[SENTINEL 2] "+state+"\nLast poll: "+str(self.last_poll)+"\nCoverage: "+
                    json.dumps(self.coverage,indent=2)+"\nUnique events observed: "+str(self.detector.observed)+
                    "\nStorage: "+str(self.path)+"\nStorage error: "+str(self.storage_error)+
                    "\nNo evidence does not establish safety; Sysmon must be installed and configured independently.")
            if action=="alerts":
                rows=list(self.detector.alerts)[-20:]
                return "[SENTINEL 2] Session alerts\n"+("\n".join(
                    f"{x['timestamp']} | {x['severity']} | {x['kind']} | {x['channel']} #{x['record_id']} | {x['finding']} {x['recommendation']}" for x in rows)
                    or "No session alerts. Coverage may be incomplete.")
            if action=="incidents":
                return "[SENTINEL 2] Correlated session incidents\n"+("\n".join(json.dumps(x) for x in list(self.detector.incidents)[-10:]) or "No correlated incidents; not proof of safety.")
            return HELP

