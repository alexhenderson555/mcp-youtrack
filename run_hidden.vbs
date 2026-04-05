Option Explicit

' Runs an arbitrary command line hidden (no console window).
' Usage:
'   wscript run_hidden.vbs <commandLine>
' Example:
'   wscript run_hidden.vbs "powershell -NoProfile -ExecutionPolicy Bypass -File start.ps1"

Dim shell, cmd, i
Set shell = CreateObject("WScript.Shell")

cmd = ""
For i = 0 To WScript.Arguments.Count - 1
  If i > 0 Then cmd = cmd & " "
  cmd = cmd & WScript.Arguments(i)
Next

If Len(Trim(cmd)) = 0 Then
  ' Some launchers probe this script without arguments. Exit quietly.
  WScript.Quit 0
End If

' 0 = hidden window, False = do not wait
shell.Run cmd, 0, False
