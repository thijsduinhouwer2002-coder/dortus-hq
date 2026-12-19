"""Eenmalige, alleen-lezen HP-diagnose. Geen Blender-start. --processen toont alleen groepen.
https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem
https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-performance-problems-in-windows
"""
import argparse
import json
import re
import subprocess

METING = """
$ErrorActionPreference = 'Stop'
$os = Get-CimInstance Win32_OperatingSystem -Property TotalVisibleMemorySize
$m = Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory -Property AvailableMBytes,CommittedBytes,CommitLimit
@{
    totaal_kib = $os.TotalVisibleMemorySize
    vrij_mib = $m.AvailableMBytes
    gebruikt_bytes = $m.CommittedBytes
    limiet_bytes = $m.CommitLimit
} | ConvertTo-Json -Compress
"""


def beoordeel(totaal_kib, vrij_mib, gebruikt_bytes, limiet_bytes):
    waarden = (totaal_kib, vrij_mib, gebruikt_bytes, limiet_bytes)
    if any(type(x) is not int or x < 0 for x in waarden):
        raise ValueError("Onbekende geheugenmeting")
    totaal = totaal_kib // 1024
    if not totaal or vrij_mib > totaal or not limiet_bytes or gebruikt_bytes > limiet_bytes:
        raise ValueError("Inconsistente geheugenmeting")
    ruimte = (limiet_bytes - gebruikt_bytes) // (1024 ** 2)
    limiet = limiet_bytes // (1024 ** 2)
    regels = []
    for naam, vrij, plafond, grens in (("RAM", vrij_mib, totaal, 6144),
                                       ("Commit", ruimte, limiet, 8192)):
        tekort = max(0, grens - vrij)
        status = ("boven huidig plafond" if plafond < grens else
                  "tekort" if tekort else "marge gehaald")
        regels.append(f"{naam} vrij {vrij}, plafond {plafond}, tekort {tekort} MiB ({status})")
    return regels


# https://learn.microsoft.com/en-us/windows/win32/wmisdk/monitoring-performance-data
PROCESSEN = """
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$p = @(Get-CimInstance Win32_PerfFormattedData_PerfProc_Process -Property Name,IDProcess,WorkingSetPrivate |
    Where-Object { $_.IDProcess -gt 0 -and $_.Name -ne '_Total' } |
    Select-Object Name,WorkingSetPrivate)
ConvertTo-Json -InputObject $p -Compress
"""

GROEPEN = {
    "Browser": ("chrome", "firefox", "msedge", "brave", "opera"),
    "Blender": ("blender",),
    "Claude": ("claude", "claude-code"),
    "Codex": ("codex", "codex-app"),
    "WebView": ("msedgewebview2",),
    "Node": ("node",),
    "Python": ("python", "pythonw", "python3"),
    "Virtuele machine": ("vmmem", "vmmemwsl"),
    "Windows": ("svchost", "system", "memory compression", "dwm", "explorer", "msmpeng"),
}


def groepen(rijen):
    """Tel alleen privaat fysiek geheugen. Geen namen van onbekende apps in de uitvoer."""
    if not isinstance(rijen, list) or not rijen:
        raise ValueError("Geen procesmeting")
    som = {}
    aantal = {}
    for rij in rijen:
        naam = rij.get("Name")
        waarde = rij.get("WorkingSetPrivate")
        if not isinstance(naam, str) or not naam or type(waarde) is not int or waarde < 0:
            raise ValueError("Onvolledige procesmeting")
        basis = re.sub(r"#\d+$", "", naam.lower())
        if basis in ("_total", "idle"):
            continue
        groep = next((k for k, namen in GROEPEN.items() if basis in namen), "Overige samen")
        som[groep] = som.get(groep, 0) + waarde
        aantal[groep] = aantal.get(groep, 0) + 1
    if not any(som.values()):
        raise ValueError("Geen meetbaar procesgeheugen")
    return [f"{k} ({aantal[k]}) {som[k] // 1048576} MiB"
            for k in sorted(som, key=som.get, reverse=True)]


def meet(opdracht):
    uitvoer = subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", opdracht],
        timeout=30, stderr=subprocess.DEVNULL)
    return json.loads(uitvoer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--processen", action="store_true")
    if parser.parse_args().processen:
        try:
            print("Privéwerkset per groep, deel van het RAM. Geen schatting van vrij te maken RAM.")
            print(*groepen(meet(PROCESSEN)), sep="\n")
        except (ValueError, TypeError, AttributeError, OSError, subprocess.SubprocessError):
            print("Procesmeting onbekend. Controleer lokaal in Taakbeheer.")
    print(*beoordeel(**meet(METING)), sep="\n")
    print("Momentopname. Alleen de serie controleert de startvoorwaarden opnieuw.")
