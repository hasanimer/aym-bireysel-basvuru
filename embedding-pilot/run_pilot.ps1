cd $PSScriptRoot
$env:PYTHONIOENCODING='utf-8'; $env:HF_HUB_OFFLINE='1'
if (!(Test-Path chunks.jsonl)) { $env:AYM_DIR="$PSScriptRoot\veri\"; ..\venv\Scripts\python.exe chunk.py *>> console_chunk.txt }
if (!(Test-Path vec_bge-m3.npy)) { ..\venv\Scripts\python.exe embed.py bge-m3 *>> console_bge-m3.txt }
if (!(Test-Path vec_bilge.npy)) { ..\venv\Scripts\python.exe embed.py bilge *>> console_bilge.txt }
if (!(Test-Path sonuc_pilot.json)) { ..\venv\Scripts\python.exe evaluate.py *>> console_eval.txt }
