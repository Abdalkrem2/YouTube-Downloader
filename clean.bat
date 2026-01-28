@echo off
echo STARTING CLEANUP
taskkill /f /im python.exe > nul 2>&1
if exist python (
    echo FOUND PYTHON FILE
    del /f /q python
    if exist python (
        echo FAILED TO DELETE PYTHON FILE
        ren python python.old
    ) else (
        echo DELETED PYTHON FILE
    )
) else (
    echo PYTHON FILE NOT FOUND
)

echo RUNNING TEST NODE
"C:\Users\abdal\AppData\Local\Python\bin\python.exe" test_node.py
