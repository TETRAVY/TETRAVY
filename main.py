"""TETRAVY Alpha 1.0.8: clean-room defensive desktop application."""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from collections import deque
import math
import sys
import json
import queue
import threading
from pathlib import Path
from datetime import datetime
import psutil
from tetravy import __version__
from tetravy.core import CITIES, city_time, file_sha256, Memory, Minefield
from tetravy.sentinel2 import Sensor
from tetravy.validation import run_validation, export_report

BG="#101719"; PANEL="#172225"; EDGE="#294145"; GREEN="#70ecc2"; MUTED="#9aafad"; TEXT="#e6f4f0"

class Desktop(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"TETRAVY • Alpha {__version__} • Defensive Edition")
        self.geometry("1110x720"); self.minsize(850,600); self.configure(bg=BG)
        self.option_add("*Font", ("Segoe UI", 10))
        self.history=deque(maxlen=60); self.monitoring=True
        self.readings={}; self.jobs=queue.Queue(); self.memory=Memory()
        self.sentinel=Sensor(); self.sentinel_view="status"; self.sentinel_rendered=None
        self.validation_report=None; self.validation_busy=False; self.validation_repetitions=tk.StringVar(value="1")
        self.city=tk.StringVar(value="Los Angeles")
        self.mode=tk.StringVar(value="Balanced")
        self.page=""
        self.speaking=False
        self.hash_generation=0
        self.protocol("WM_DELETE_WINDOW", self.close)
        self._build()
        self.show("Overview")
        psutil.cpu_percent(interval=None)
        self.after(1000,self.tick)
        self.after(150,self.poll)
    def label(self, parent, text="", size=10, fg=TEXT, **kw):
        return tk.Label(parent,text=text,font=("Segoe UI",size),fg=fg,bg=parent.cget("bg"),**kw)
    def button(self,parent,text,command,**kw):
        return tk.Button(parent,text=text,command=command,bg=PANEL,fg=GREEN,activebackground=EDGE,
                         activeforeground=TEXT,relief="flat",padx=12,pady=7,**kw)
    def _build(self):
        top=tk.Frame(self,bg=PANEL); top.pack(fill="x")
        brand=tk.Frame(top,bg=PANEL); brand.pack(side="left",padx=24,pady=15)
        self.label(brand,"T E T R A V Y",19,GREEN).pack(anchor="w")
        self.label(brand,f"Alpha {__version__}  /  Defensive Edition",10,MUTED).pack(anchor="w")
        self.clock=self.label(top,"",13); self.clock.pack(side="right",padx=22)
        shell=tk.Frame(self,bg=BG); shell.pack(fill="both",expand=True,padx=14,pady=14)
        nav=tk.Frame(shell,bg=PANEL,width=190); nav.pack(side="left",fill="y"); nav.pack_propagate(False)
        self.label(nav,"WORKSPACE",10,MUTED).pack(anchor="w",padx=14,pady=(16,10))
        for p in ("Overview","Blue Sentinel","Validation Lab","Purple Intel","Geo Intelligence","Quantum Lab","Memory","Games","Settings"):
            self.button(nav,p,lambda p=p:self.show(p),anchor="w").pack(fill="x",padx=7,pady=3)
        self.label(nav,"●  Local-only tools",10,GREEN).pack(side="bottom",pady=15)
        self.content=tk.Frame(shell,bg=BG); self.content.pack(side="left",fill="both",expand=True,padx=(16,0))
        self.status=self.label(self,"Ready • No network scanning or remote actions",10,MUTED)
        self.status.pack(fill="x",pady=(0,8))
    def show(self,page):
        if self.page=="Memory" and hasattr(self,"notes") and self.notes.winfo_exists():
            if self.notes.edit_modified() and not messagebox.askyesno("Unsaved memory","Leave without saving this note?"):
                return
        self.hash_generation+=1
        self.page=page
        for child in self.content.winfo_children(): child.destroy()
        self.label(self.content,page,23,GREEN).pack(anchor="w",pady=(2,12))
        getattr(self,"view_"+page.lower().replace(" ","_"))()
        self.refresh()
    def close(self):
        if self.page=="Memory" and self.alive("notes") and self.notes.edit_modified():
            if not messagebox.askyesno("Unsaved memory","Close without saving this note?"):return
        self.sentinel.report("stop")
        self.destroy()
    def pane(self,text=None):
        p=tk.Frame(self.content,bg=PANEL,highlightbackground=EDGE,highlightthickness=1)
        p.pack(fill="x",pady=6)
        if text: self.label(p,text,12,GREEN).pack(anchor="w",padx=15,pady=12)
        return p
    def view_overview(self):
        p=self.pane()
        left=tk.Frame(p,bg=PANEL); left.pack(side="left",padx=18,pady=12)
        c=tk.Canvas(left,width=224,height=165,bg=PANEL,highlightthickness=0); c.pack()
        for rr in (72,61,47,35):
            c.create_oval(112-rr,82-rr,112+rr,82+rr,outline=EDGE,width=1)
        for a in range(0,360,45):
            t=math.radians(a); c.create_line(112+55*math.cos(t),82+55*math.sin(t),112+70*math.cos(t),82+70*math.sin(t),fill=GREEN)
        c.create_polygon(112,38,150,106,74,106,outline=GREEN,fill="",width=2)
        c.create_line(92,80,132,80,fill=GREEN,width=2); c.create_text(112,136,text="TETRAVY",fill=GREEN,font=("Segoe UI",10,"bold"))
        right=tk.Frame(p,bg=PANEL); right.pack(side="left",fill="both",expand=True,padx=(0,18),pady=15)
        self.label(right,"Local defensive workspace",16).pack(anchor="w")
        self.label(right,"System telemetry, advisory notes, research and utilities.",10,MUTED,wraplength=380,justify="left").pack(anchor="w",pady=5)
        self.summary=self.label(right,"Collecting metrics…",14,GREEN,justify="left"); self.summary.pack(anchor="w",pady=10)
        self.button(right,"Speak system status",self.speak).pack(anchor="w")
        self.draw_monitor()
    def view_blue_sentinel(self):
        p=self.pane("Sentinel 2.0 • Windows event monitoring")
        self.metrics=self.label(p,"Waiting for sample...",11)
        self.metrics.pack(anchor="w",padx=15,pady=(0,6))
        self.alerts=self.label(p,"Waiting for telemetry",10,MUTED,wraplength=580,justify="left")
        self.alerts.pack(anchor="w",padx=15,pady=(0,5))
        self.label(p,"Explicit start • read-only local event collection • no automatic response",10,MUTED,wraplength=590,justify="left").pack(anchor="w",padx=15)
        row=tk.Frame(p,bg=PANEL);row.pack(fill="x",padx=15,pady=10)
        self.button(row,"Start",lambda:self.sentinel_action("start")).pack(side="left",padx=(0,5))
        self.button(row,"Stop",lambda:self.sentinel_action("stop")).pack(side="left")
        for view,label in (("status","Coverage"),("alerts","Alerts"),("incidents","Incidents")):
            self.button(row,label,lambda v=view:self.sentinel_select(v)).pack(side="left",padx=(5,0))
        self.label(p,"Local, pseudonymized session snapshot; coverage may be incomplete.",10,MUTED,wraplength=590,justify="left").pack(anchor="w",padx=15,pady=(0,10))
        report=tk.Frame(self.content,bg=PANEL,highlightbackground=EDGE,highlightthickness=1)
        report.pack(fill="both",expand=True,pady=6)
        scrollbar=tk.Scrollbar(report);scrollbar.pack(side="right",fill="y")
        self.sentinel_text=tk.Text(report,bg=PANEL,fg=TEXT,relief="flat",wrap="word",padx=12,pady=12,yscrollcommand=scrollbar.set,state="disabled")
        self.sentinel_text.pack(side="left",fill="both",expand=True)
        scrollbar.config(command=self.sentinel_text.yview)
        self.sentinel_rendered=None
        self.sentinel_select("status")
    def sentinel_select(self,view):
        self.sentinel_view=view
        self.refresh_sentinel()
    def sentinel_action(self,action):
        if action=="start" and not messagebox.askyesno("Start Sentinel 2.0","Read selected local Windows event logs and save a pseudonymized session summary to your profile? No changes will be made to system security settings."):
            return
        self.status.config(text=self.sentinel.report(action))
        self.sentinel_select("status")
    def refresh_sentinel(self):
        if not self.alive("sentinel_text"):return
        text=self.sentinel.report(self.sentinel_view)
        if text==self.sentinel_rendered:return
        self.sentinel_rendered=text
        pos=self.sentinel_text.yview()[0]
        self.sentinel_text.config(state="normal")
        self.sentinel_text.delete("1.0","end")
        self.sentinel_text.insert("1.0",text)
        self.sentinel_text.config(state="disabled")
        self.sentinel_text.yview_moveto(pos)
    def view_validation_lab(self):
        p=self.pane("Blue Sentinel • Synthetic validation")
        self.label(p,"Fixed, fictional event fixtures. Does not run commands, access live logs, or send network traffic.",10,MUTED,wraplength=570,justify="left").pack(anchor="w",padx=15)
        row=tk.Frame(p,bg=PANEL);row.pack(fill="x",padx=15,pady=12)
        self.label(row,"Suite repetitions",10).pack(side="left",padx=(0,6))
        self.validation_combo=ttk.Combobox(row,textvariable=self.validation_repetitions,values=["1","10","25"],state="readonly",width=5)
        self.validation_combo.pack(side="left")
        self.validation_run=self.button(row,"Run fixtures",self.start_validation)
        self.validation_run.pack(side="left",padx=8)
        self.validation_export=self.button(row,"Export JSON",self.save_validation)
        self.validation_export.pack(side="left")
        self.validation_summary=self.label(p,"",11,GREEN,wraplength=580,justify="left")
        self.validation_summary.pack(anchor="w",padx=15,pady=(0,12))
        table=tk.Frame(self.content,bg=PANEL,highlightbackground=EDGE,highlightthickness=1)
        table.pack(fill="both",expand=True,pady=6)
        sb=tk.Scrollbar(table);sb.pack(side="right",fill="y")
        self.validation_text=tk.Text(table,bg=PANEL,fg=TEXT,relief="flat",wrap="word",padx=12,pady=12,yscrollcommand=sb.set,state="disabled")
        self.validation_text.pack(side="left",fill="both",expand=True)
        sb.config(command=self.validation_text.yview)
        self.render_validation()
    def start_validation(self):
        if self.validation_busy:return
        count=int(self.validation_repetitions.get())
        self.validation_busy=True
        self.validation_report=None
        self.render_validation()
        def worker():
            try:self.jobs.put(("validation",run_validation(count)))
            except Exception:self.jobs.put(("validation_error","Synthetic validation could not complete."))
        threading.Thread(target=worker,daemon=True).start()
    def render_validation(self):
        if not self.alive("validation_run"):return
        self.validation_run.config(state="disabled" if self.validation_busy else "normal")
        self.validation_export.config(state="normal" if self.validation_report is not None and not self.validation_busy else "disabled")
        d=self.validation_report
        if self.validation_busy:
            summary="Running synthetic fixtures…"; body="No live security actions are being performed."
        elif d is None:
            summary="Not started";body="Select a repetition count and run the fixed fixture suite."
        else:
            summary=f"{d['passed']}/{d['total']} fixture checks passed  •  {d['wall_ms']:.1f} ms total"
            lines=[f"Scenario processing (first suite, of {d['repetitions']}):"]
            for r in d["results"]:
                if r["iteration"]!=1:continue
                lines.extend([f"{'PASS' if r['passed'] else 'FAIL'} | {r['scenario']}", f"    Expected findings: {', '.join(r['expected_findings']) or 'none'}",f"    Observed findings: {', '.join(r['observed_findings']) or 'none'}",f"    Incidents: {r['observed_incidents']}  •  {r['processing_ms']:.3f} ms"])
            lines.extend(["",f"Process CPU time: {d['process_cpu_ms']:.2f} ms",f"Process RSS before: {d['process_rss_before_mib']:.2f} MiB",f"Sampled process RSS peak: {d['process_rss_peak_sampled_mib']:.2f} MiB","",d["limitations"]])
            body="\n".join(lines)
        self.validation_summary.config(text=summary)
        self.validation_text.config(state="normal")
        self.validation_text.delete("1.0","end")
        self.validation_text.insert("1.0",body)
        self.validation_text.config(state="disabled")
    def save_validation(self):
        if self.validation_report is None:return
        path=filedialog.asksaveasfilename(defaultextension=".json",initialfile="tetravy-synthetic-validation.json",filetypes=[("JSON","*.json")])
        if not path:return
        try:
            export_report(self.validation_report,path)
            self.status.config(text="Synthetic test report saved.")
        except FileExistsError:messagebox.showinfo("Export","Choose a new filename; existing files are not overwritten.")
        except OSError as e:messagebox.showerror("Export",str(e))
    def draw_monitor(self):
        p=self.pane("Local telemetry • CPU history")
        self.graph=tk.Canvas(p,height=155,bg=PANEL,highlightthickness=0)
        self.graph.pack(fill="x",padx=15,pady=(0,12))
        self.metrics=self.label(p,"Waiting for sample...",11)
        self.metrics.pack(anchor="w",padx=15,pady=(0,12))
    def view_purple_intel(self):
        p=self.pane("Advisory review")
        self.label(p,"Paste or enter an advisory summary for local review. No network queries.",10,MUTED).pack(anchor="w",padx=15)
        self.advisory=tk.Text(p,height=12,bg=BG,fg=TEXT,insertbackground=TEXT,wrap="word",relief="flat")
        self.advisory.pack(fill="x",padx=15,pady=10)
        line=tk.Frame(p,bg=PANEL); line.pack(fill="x",padx=15,pady=(0,14))
        self.severity=ttk.Combobox(line,values=["Unrated","Low","Medium","High","Critical"],state="readonly",width=14)
        self.severity.set("Unrated"); self.severity.pack(side="left")
        self.button(line,"Save review to memory",self.save_advisory).pack(side="left",padx=8)
        self.label(p,"Severity is a user-entered label; confirm it against the original advisory.",10,MUTED,wraplength=600,justify="left").pack(anchor="w",padx=15,pady=(0,12))
    def save_advisory(self):
        value=self.advisory.get("1.0","end-1c").strip()
        if not value: return
        try:
            old=self.memory.load()
            self.memory.save(old+"\n\n"+datetime.now().isoformat(timespec="seconds")+" | "+self.severity.get()+"\n"+value)
            self.status.config(text="Advisory review saved locally.")
        except (OSError,ValueError) as e: messagebox.showerror("Memory",str(e))
    def view_geo_intelligence(self):
        p=self.pane("City clock")
        ttk.Combobox(p,textvariable=self.city,values=list(CITIES),state="readonly").pack(anchor="w",padx=15,pady=5)
        self.citylabel=self.label(p,"",23,GREEN); self.citylabel.pack(anchor="w",padx=15,pady=10)
        self.label(p,"Offline timezone reference • no IP geolocation, live feeds or weather.",10,MUTED).pack(anchor="w",padx=15,pady=(0,15))
    def view_quantum_lab(self):
        p=self.pane("SHA-256 file integrity")
        self.label(p,"Choose one local file to calculate a hash. Contents are not uploaded.",10,MUTED).pack(anchor="w",padx=15)
        self.hashbtn=self.button(p,"Choose file",self.hashfile); self.hashbtn.pack(anchor="w",padx=15,pady=10)
        self.hashvalue=tk.StringVar(value="No file selected")
        e=tk.Entry(p,textvariable=self.hashvalue,state="readonly",readonlybackground=BG,fg=TEXT,relief="flat")
        e.pack(fill="x",padx=15,pady=(0,10))
        self.button(p,"Copy hash",lambda:self.copy(self.hashvalue.get())).pack(anchor="w",padx=15,pady=(0,14))
        self.label(p,"This uses conventional cryptographic hashing, not quantum computing.",10,MUTED).pack(anchor="w",padx=15,pady=(0,14))
    def copy(self,text):
        self.clipboard_clear(); self.clipboard_append(text)
    def hashfile(self):
        path=filedialog.askopenfilename()
        if not path:return
        self.hashvalue.set("Calculating…"); self.hashbtn.config(state="disabled")
        self.hash_generation+=1; generation=self.hash_generation
        def worker():
            try: self.jobs.put(("hash",(generation,file_sha256(path))))
            except OSError as e:self.jobs.put(("hash",(generation,"Error: "+str(e))))
        threading.Thread(target=worker,daemon=True).start()
    def view_memory(self):
        p=self.pane("Explicitly saved local notes")
        self.notes=tk.Text(p,height=15,bg=BG,fg=TEXT,insertbackground=TEXT,wrap="word",relief="flat")
        self.notes.pack(fill="x",padx=15,pady=10)
        try:self.notes.insert("1.0",self.memory.load())
        except (OSError,ValueError) as e: messagebox.showerror("Memory",str(e))
        self.notes.edit_modified(False)
        row=tk.Frame(p,bg=PANEL);row.pack(fill="x",padx=15,pady=(0,14))
        self.button(row,"Save notes",self.save_notes).pack(side="left")
        self.button(row,"Delete saved notes",self.delete_notes).pack(side="left",padx=7)
        self.label(p,"Notes are unencrypted in your local profile; do not store secrets.",10,MUTED).pack(anchor="w",padx=15,pady=(0,12))
    def save_notes(self):
        try:
            self.memory.save(self.notes.get("1.0","end-1c"));self.notes.edit_modified(False)
            self.status.config(text="Notes saved locally.")
        except OSError as e:messagebox.showerror("Memory",str(e))
    def delete_notes(self):
        if messagebox.askyesno("Delete memory","Permanently delete saved notes?"):
            try:self.memory.clear();self.notes.delete("1.0","end");self.notes.edit_modified(False)
            except OSError as e:messagebox.showerror("Memory",str(e))
    def view_games(self):
        p=self.pane("Minesweeper")
        self.mine_status=self.label(p,"Reveal cells • right-click to flag",11,MUTED)
        self.mine_status.pack(anchor="w",padx=15)
        self.board=tk.Frame(p,bg=PANEL); self.board.pack(anchor="w",padx=15,pady=10)
        self.button(p,"New game",self.new_game).pack(anchor="w",padx=15,pady=(0,14))
        self.new_game()
    def new_game(self):
        self.field=Minefield()
        for c in self.board.winfo_children():c.destroy()
        self.tiles={}
        for r in range(8):
            for c in range(8):
                cell=(r,c)
                b=tk.Button(self.board,text="·",width=3,height=1,bg=EDGE,fg=TEXT,relief="flat",command=lambda cell=cell:self.reveal(cell))
                b.grid(row=r,column=c,padx=2,pady=2)
                b.bind("<Button-3>",lambda e,cell=cell:self.flag(cell))
                self.tiles[cell]=b
        self.render_game()
    def reveal(self,cell):self.field.reveal(cell);self.render_game()
    def flag(self,cell):self.field.flag(cell);self.render_game()
    def render_game(self):
        f=self.field
        self.mine_status.config(text={"playing":f"{len(f.flags)} flags / {f.count} mines","won":"Board cleared!","lost":"Mine hit. Start a new game."}[f.state])
        for cell,b in self.tiles.items():
            if f.state=="lost" and cell in (f.mines or set()):b.config(text="×",fg="#ff8b8b",bg=BG)
            elif cell in f.opened:b.config(text=str(f.number(cell) or ""),bg=BG,fg=GREEN)
            elif cell in f.flags:b.config(text="⚑",fg=GREEN,bg=EDGE)
            else:b.config(text="·",fg=TEXT,bg=EDGE)
    def view_settings(self):
        p=self.pane("Privacy and resource mode")
        self.monitor_btn=self.button(p,"Pause local monitoring" if self.monitoring else "Resume local monitoring",self.toggle_monitor)
        self.monitor_btn.pack(anchor="w",padx=15,pady=6)
        for m in ("Balanced","Eco"):
            tk.Radiobutton(p,text=m,variable=self.mode,value=m,bg=PANEL,fg=TEXT,selectcolor=BG,activebackground=PANEL,activeforeground=TEXT).pack(anchor="w",padx=15)
        self.label(p,"Balanced: 2-second resource samples • Eco: 5-second samples. Sentinel event polling is separately controlled in Blue Sentinel. No camera, microphone, screen capture or telemetry uploads.",10,MUTED,wraplength=600,justify="left").pack(anchor="w",padx=15,pady=14)
        self.label(p,"Closing the app stops monitoring. No background service is installed.",10,MUTED).pack(anchor="w",padx=15,pady=(0,12))
    def toggle_monitor(self):
        self.monitoring=not self.monitoring
        if not self.monitoring:self.history.clear();self.readings={}
        self.monitor_btn.config(text="Pause local monitoring" if self.monitoring else "Resume local monitoring")
        self.status.config(text="Monitoring enabled." if self.monitoring else "Monitoring paused.")
    def tick(self):
        if self.monitoring:
            try:
                cpu=psutil.cpu_percent();vm=psutil.virtual_memory()
                disk=psutil.disk_usage(str(Path.home().anchor))
                freq=psutil.cpu_freq()
                self.readings={"cpu":cpu,"ram":vm.percent,"disk":disk.percent,"mhz":freq.current if freq else None}
                self.history.append(cpu)
            except (OSError,psutil.Error):
                self.readings={};self.status.config(text="Some system counters unavailable.")
        self.refresh()
        self.after(5000 if self.mode.get()=="Eco" else 2000,self.tick)
    def alive(self,name):return hasattr(self,name) and getattr(self,name).winfo_exists()
    def refresh(self):
        try:self.clock.config(text=city_time(self.city.get()))
        except Exception:self.clock.config(text=datetime.now().strftime("%H:%M:%S"))
        if self.alive("citylabel"):self.citylabel.config(text=self.clock.cget("text"))
        d=self.readings
        s=(f"CPU {d['cpu']:.0f}%     RAM {d['ram']:.0f}%     Disk used {d['disk']:.0f}%"
           if d else ("Monitoring paused" if not self.monitoring else "Waiting for telemetry"))
        if self.alive("summary"):self.summary.config(text=s)
        if self.alive("metrics"):self.metrics.config(text=s+(f"     {d['mhz']/1000:.2f} GHz" if d and d["mhz"] else ""))
        if self.alive("alerts"):
            alerts=[f"{k.upper()} above 85%" for k in ("cpu","ram","disk") if d and d[k]>85]
            self.alerts.config(text=" • ".join(alerts) or ("No resource threshold exceeded in latest sample (not a security verdict)." if d else s))
        self.refresh_sentinel()
        if self.alive("graph"):
            c=self.graph;c.delete("all");w=max(c.winfo_width(),300);h=150
            for v in (0,25,50,75,100):
                y=10+(100-v)*1.25;c.create_line(35,y,w-5,y,fill=EDGE);c.create_text(18,y,text=str(v),fill=MUTED,font=("Segoe UI",8))
            points=[]
            for i,v in enumerate(self.history):points.extend((35+i*(w-42)/59,10+(100-v)*1.25))
            if len(points)>=4:c.create_line(*points,fill=GREEN,width=2)
    def speak(self):
        if self.speaking:return
        if not self.readings: self.status.config(text="No telemetry available to speak.");return
        d=self.readings;line=f"CPU is at {d['cpu']:.0f} percent. Memory is at {d['ram']:.0f} percent."
        self.speaking=True
        def worker():
            try:
                import pyttsx3
                engine=pyttsx3.init();engine.say(line);engine.runAndWait();self.jobs.put(("voice","Status spoken."))
            except Exception as e:self.jobs.put(("voice","Voice unavailable; install the optional local speech dependency."))
        threading.Thread(target=worker,daemon=True).start()
    def poll(self):
        while True:
            try:kind,value=self.jobs.get_nowait()
            except queue.Empty:break
            if kind=="hash" and self.alive("hashbtn") and value[0]==self.hash_generation:
                self.hashvalue.set(value[1]);self.hashbtn.config(state="normal")
            if kind=="voice":self.status.config(text=value);self.speaking=False
            if kind=="validation":
                self.validation_report=value; self.validation_busy=False;self.render_validation()
            if kind=="validation_error":
                self.validation_busy=False;self.status.config(text=value);self.render_validation()
        self.after(300,self.poll)

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--self-test":
        result = run_validation()
        check = {
            "version": __version__,
            "fixture_passed": result["passed"],
            "fixture_total": result["total"],
            "city_clock": city_time("Los Angeles"),
            "cpu_sample": psutil.cpu_percent(),
            "scope": "Frozen application dependency check; GUI and live sensor not tested.",
        }
        Path(sys.argv[2]).write_text(json.dumps(check, indent=2), encoding="utf-8")
        raise SystemExit(0 if check["fixture_passed"] == check["fixture_total"] else 1)
    Desktop().mainloop()
