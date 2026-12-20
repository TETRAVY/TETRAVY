"""Offline Sentinel validation using fixed, invented event dictionaries only.

No live event logs, commands, processes, network endpoints or attack tools
are invoked. Results establish fixture correctness, not detection efficacy.
"""
from __future__ import annotations
import json
import time
from datetime import datetime, timezone
from pathlib import Path
import psutil
from tetravy.sentinel2 import Detector

SECURITY = "Security"
SYSTEM = "System"
DEFENDER = "Microsoft-Windows-Windows Defender/Operational"

def _event(channel, eid, record, data=None):
    epoch=1735689600+record
    return {"channel":channel,"id":eid,"record":f"fixture-{record}",
            "epoch":epoch,"when":datetime.fromtimestamp(epoch,timezone.utc).isoformat(),
            "data":dict(data or {})}

def fixtures():
    account={"TargetUserName":"fixture-user","TargetDomainName":"FIXTURE","IpAddress":"192.0.2.10"}
    return (
        {"name":"Routine sign-in", "events":[_event(SECURITY,4624,1,{**account,"LogonType":"3"})],
         "alerts":set(),"incidents":0},
        {"name":"Authentication anomaly", "events":[_event(SECURITY,4625,i,account) for i in range(1,6)],
         "alerts":{"Repeated failed logons"},"incidents":0},
        {"name":"Correlated authentication findings", "events":[_event(SECURITY,4625,i,account) for i in range(1,6)] + [_event(SECURITY,4624,6,{**account,"LogonType":"3"})],
         "alerts":{"Repeated failed logons","Remote logon after failures"},"incidents":1},
        {"name":"Endpoint protection finding", "events":[_event(DEFENDER,1116,1)],
         "alerts":{"Defender detection"},"incidents":0},
        {"name":"System change review", "events":[_event(SYSTEM,7045,1)],
         "alerts":{"Service installation"},"incidents":0},
        {"name":"Audit integrity finding", "events":[_event(SECURITY,1102,1)],
         "alerts":{"Security log cleared"},"incidents":0},
        {"name":"Repeated evidence deduplication", "events":[_event(DEFENDER,1116,1)]*3,
         "alerts":{"Defender detection"},"incidents":0,"unique":1},
    )

def run_validation(repetitions=1):
    if repetitions not in (1,10,25):
        raise ValueError("Choose 1, 10 or 25 fixture-suite repetitions.")
    process=psutil.Process()
    rss_before=process.memory_info().rss
    rss_peak=rss_before
    start_wall=time.perf_counter();start_cpu=time.process_time()
    rows=[];all_passed=0;total=0;input_events=0
    for run in range(repetitions):
        for case in fixtures():
            detector=Detector()
            started=time.perf_counter()
            detector.ingest(case["events"])
            elapsed=(time.perf_counter()-started)*1000
            kinds={a["kind"] for a in detector.alerts}
            observed_incidents=len(detector.incidents)
            unique_expected=case.get("unique",len(case["events"]))
            success=(kinds==case["alerts"] and observed_incidents==case["incidents"]
                     and detector.observed==unique_expected and len(detector.alerts)==len(case["alerts"]))
            total+=1;all_passed+=int(success);input_events+=len(case["events"])
            # Report only synthetic, derived outcomes; raw fields are never exported.
            rows.append({"iteration":run+1,"scenario":case["name"],"passed":success,
                         "expected_findings":sorted(case["alerts"]),"observed_findings":sorted(kinds),
                         "expected_incidents":case["incidents"],"observed_incidents":observed_incidents,
                         "expected_unique_events":unique_expected,"observed_unique_events":detector.observed,
                         "processing_ms":round(elapsed,4)})
            rss_peak=max(rss_peak,process.memory_info().rss)
    return {"schema_version":1,"scope":"Fixed synthetic fixture suite; no live security actions",
            "generated_utc":datetime.now(timezone.utc).isoformat(),
            "repetitions":repetitions,"passed":all_passed,"total":total,"fixture_events_processed":input_events,
            "wall_ms":round((time.perf_counter()-start_wall)*1000,3),
            "process_cpu_ms":round((time.process_time()-start_cpu)*1000,3),
            "process_rss_before_mib":round(rss_before/1048576,3),
            "process_rss_peak_sampled_mib":round(rss_peak/1048576,3),
            "results":rows,
            "limitations":"Fixture agreement only. No actual detection-rate or live alert latency measurement; timing is in-process ingestion, RSS includes the entire app and peak is sampled."}

def export_report(report, filename):
    path=Path(filename)
    # Refuse to overwrite silently; callers must use a new filename.
    with path.open("x", encoding="utf-8") as stream:
        json.dump(report,stream,indent=2,ensure_ascii=False)
        stream.write("\n")
