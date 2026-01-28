@echo off
echo Testing System Node...
"C:\Program Files\nodejs\node.exe" -v > node_test.txt 2>&1
if %errorlevel% neq 0 (
    echo Node Failed with error %errorlevel% >> node_test.txt
) else (
    echo Node execution successful >> node_test.txt
)
type node_test.txt
