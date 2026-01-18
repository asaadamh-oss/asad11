Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")

' Get the directory where this script is located
CurrentDir = FSO.GetParentFolderName(WScript.ScriptFullName)

' Change the working directory to the script's location
WshShell.CurrentDirectory = CurrentDir

' Check if venv exists and use it, otherwise fallback to global python
If FSO.FileExists(CurrentDir & "\.venv\Scripts\pythonw.exe") Then
    PythonPath = Chr(34) & CurrentDir & "\.venv\Scripts\pythonw.exe" & Chr(34)
Else
    PythonPath = "python"
End If

' Run the python server silently (0 = hide window)
WshShell.Run PythonPath & " serve.py", 0, False
