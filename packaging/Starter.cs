using System;
using System.Diagnostics;
using System.IO;
using System.Windows.Forms;
internal static class Starter {
    [STAThread] static void Main(string[] args) {
        string dir=AppDomain.CurrentDomain.BaseDirectory;
        try {
            if(StartupPermission.HandOff(args)) return;
            var p=new ProcessStartInfo {
                FileName=Path.Combine(dir,@"python\pythonw.exe"),
                Arguments="-E -s -B -X utf8 \""+Path.Combine(dir,@"daily-app\daily_desktop.py")+"\"",
                WorkingDirectory=dir, UseShellExecute=false, CreateNoWindow=true
            };
            p.EnvironmentVariables["PATH"]=Path.Combine(dir,"python")+";"+p.EnvironmentVariables["PATH"];
            Process.Start(p);
        } catch(Exception e) {
            MessageBox.Show(e.Message,"影之诗日常助手",MessageBoxButtons.OK,MessageBoxIcon.Error);
        }
    }
}
