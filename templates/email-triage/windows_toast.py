"""Show a Windows notification without extra packages, through Windows PowerShell.

The texts travel as environment variables and are never part of the command,
so nothing written in an email can be run as code.

NOT TESTED ON WINDOWS. If no notification appears, see NOTIFIER.md, "Windows".
"""
import base64
import os
import subprocess

# Fills the standard Windows template "one bold line, two normal lines" and shows it.
SCRIPT = r"""
$ErrorActionPreference = 'Stop'
[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Xml.Dom.XmlDocument, Windows.Data.Xml.Dom.XmlDocument, ContentType = WindowsRuntime] | Out-Null
$xml = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText04)
$lines = $xml.GetElementsByTagName('text')
$lines.Item(0).AppendChild($xml.CreateTextNode($env:ATTENTION_TITLE)) | Out-Null
$lines.Item(1).AppendChild($xml.CreateTextNode($env:ATTENTION_SUBTITLE)) | Out-Null
$lines.Item(2).AppendChild($xml.CreateTextNode($env:ATTENTION_MESSAGE)) | Out-Null
$toast = [Windows.UI.Notifications.ToastNotification]::new($xml)
$app = '{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\WindowsPowerShell\v1.0\powershell.exe'
[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($app).Show($toast)
"""


def toast(title, subtitle, message):
    """True if Windows accepted the notification."""
    env = dict(os.environ)
    for name, value in (("ATTENTION_TITLE", title), ("ATTENTION_SUBTITLE", subtitle), ("ATTENTION_MESSAGE", message)):
        value = " ".join(str(value).replace("\x00", " ").split())
        env[name] = value[:200] or "-"  # an empty value would remove the variable
    encoded = base64.b64encode(SCRIPT.encode("utf-16-le")).decode("ascii")
    try:
        done = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-EncodedCommand", encoded],
            env=env, capture_output=True, timeout=30,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return done.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False
