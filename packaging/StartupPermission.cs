using System;
using System.ComponentModel;
using System.Diagnostics;
using System.Reflection;
using System.Security.Principal;

internal static class StartupPermission
{
    // Only the launcher requests elevation. Never forward arbitrary arguments
    // to the elevated instance or wait for it to close.
    internal static bool HandOff(string[] args)
    {
        using (WindowsIdentity current = WindowsIdentity.GetCurrent())
        {
            bool admin = new WindowsPrincipal(current).IsInRole(WindowsBuiltInRole.Administrator);
            return TryRestart(admin, args, !String.IsNullOrEmpty(
                Environment.GetEnvironmentVariable("SVWB_TIMED_PRACTICE")), Process.Start);
        }
    }

    internal static bool TryRestart(bool admin, string[] args, bool scheduled,
                                    Func<ProcessStartInfo, Process> start)
    {
        if (admin || scheduled || Array.IndexOf(args, "--standard") >= 0 ||
            Array.IndexOf(args, "--uac-checked") >= 0) return false;
        try
        {
            using (Process child = start(new ProcessStartInfo {
                FileName = Assembly.GetExecutingAssembly().Location,
                WorkingDirectory = AppDomain.CurrentDomain.BaseDirectory,
                UseShellExecute = true,
                Verb = "runas",
                Arguments = "--uac-checked"
            }))
            {
                return child != null;
            }
        }
        catch (Win32Exception error)
        {
            // ERROR_CANCELLED or elevation denied by local policy.
            if (error.NativeErrorCode == 1223 || error.NativeErrorCode == 5) return false;
            throw;
        }
    }
}
