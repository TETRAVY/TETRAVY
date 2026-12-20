"""Synthetic event tests; no live security action or Windows events required."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from tetravy.sentinel2 import Detector, Sensor, parse_windows_xml, CHANNELS, MAX_EVENTS

SYS="Microsoft-Windows-Sysmon/Operational"
def event(eid, i, data, channel="Security",epoch=1000):
    return dict(id=eid,record=str(i),channel=channel,epoch=epoch+i,when="synthetic-"+str(i),data=data)

class Tests(unittest.TestCase):
    def test_auth_and_evidence(self):
        detector=Detector()
        data={"TargetUserName":"alice","TargetDomainName":"lab","IpAddress":"192.0.2.1"}
        rows=[event(4625,i,data) for i in range(5)]+[event(4624,5,{**data,"LogonType":"3"})]
        detector.ingest(rows);detector.ingest(rows)
        self.assertEqual(detector.observed,6)
        self.assertEqual(len(detector.alerts),2)
        self.assertEqual(len(detector.incidents),1)
        self.assertNotIn("alice",json.dumps(list(detector.alerts)))
        self.assertNotIn("192.0.2.1",json.dumps(list(detector.alerts)))
    def test_unrelated_accounts_not_correlated(self):
        d=Detector();a={"TargetUserName":"a","IpAddress":"192.0.2.1"}
        b={"TargetUserName":"b","IpAddress":"192.0.2.1","LogonType":"3"}
        d.ingest([event(4625,i,a) for i in range(5)]+[event(4624,5,b)])
        self.assertEqual(len(d.alerts),1);self.assertEqual(len(d.incidents),0)
    def test_sysmon_process_and_connections(self):
        d=Detector();g={"ProcessGuid":"test"}
        rows=[event(1,0,{**g,"Image":"powershell.exe","ParentImage":"winword.exe"},SYS)]
        rows += [event(3,i,{**g,"Initiated":"true","DestinationIp":"192.0.2.1","DestinationPort":str(i)},SYS) for i in range(1,16)]
        d.ingest(rows)
        self.assertEqual(len(d.alerts),2);self.assertEqual(len(d.incidents),1)
    def test_no_alert_on_inbound_fanout(self):
        d=Detector();d.ingest([event(3,i,{"ProcessGuid":"a","Initiated":"false","DestinationIp":"192.0.2.1","DestinationPort":str(i)},SYS) for i in range(20)])
        self.assertEqual(len(d.alerts),0)
    def test_xml(self):
        raw=b'<Events><Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event"><System><EventID>4625</EventID><TimeCreated SystemTime="2026-12-17T12:00:00.1234567Z"/><EventRecordID>42</EventRecordID></System><EventData><Data Name="TargetUserName">a</Data></EventData></Event></Events>'
        rows=parse_windows_xml(raw,"Security");self.assertEqual(rows[0]["record"],"42");self.assertEqual(rows[0]["data"]["TargetUserName"],"a")
    def test_coverage_and_storage(self):
        def read(channel):
            if channel==SYS:raise PermissionError()
            return []
        with tempfile.TemporaryDirectory() as root:
            sensor=Sensor(read,Path(root)/"session.json");sensor.cycle()
            self.assertIn("unavailable",sensor.coverage[SYS])
            self.assertTrue(sensor.path.is_file())
            self.assertIn("No session alerts",sensor.report("alerts"))
    def test_cap_and_status(self):
        with tempfile.TemporaryDirectory() as root:
            sensor=Sensor(lambda c: [event(7045,i,{},c) for i in range(MAX_EVENTS)] if c=="System" else [],Path(root)/"session.json")
            sensor.cycle();self.assertIn("LIMIT REACHED",sensor.report("status"))
    def test_no_start_on_non_windows(self):
        with patch("tetravy.sentinel2.platform.system",return_value="Linux"):
            self.assertIn("Windows required",Sensor().report("start"))
if __name__=="__main__":unittest.main(verbosity=2)
