"""Eenmalige, alleen-lezen HP-diagnose. Geen Blender-start of procesgegevens.
https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem
https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-performance-problems-in-windows
"""
import json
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


if __name__ == "__main__":
    uitvoer = subprocess.check_output(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", METING],
        timeout=30, stderr=subprocess.DEVNULL)
    print(*beoordeel(**json.loads(uitvoer)), sep="\n")
    print("Momentopname. Alleen de serie controleert de startvoorwaarden opnieuw.")
