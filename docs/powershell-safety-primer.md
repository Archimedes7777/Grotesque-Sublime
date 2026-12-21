# PowerShell safety settings for your own Windows PCs

Scope: CHUMPERS and any other personal machine you administer. Do not apply this to the work laptop: IT owns its settings. Written 2026-12-21.

## Summary: recommended settings

| Setting | Recommendation | Effort | What it protects against |
|---|---|---|---|
| Paste habit | Never paste a command a web page, email, chat, or video tells you to run | Habit | "ClickFix" fake-CAPTCHA attacks, the most common way PowerShell malware starts on home PCs |
| Execution policy | **RemoteSigned** at LocalMachine scope | 1 min | Downloaded unsigned scripts running by double-click or by accident |
| Downloaded scripts | Read the whole file, then `Unblock-File` | Per script | Supply-chain tampering (same rule as SECURITY.md 4.2) |
| Script Block Logging | On, with a larger log | 5 min | Lets you reconstruct what ran after an incident |
| PowerShell 2.0 | Confirm absent | 1 min | Downgrade attacks that skip logging and AMSI |
| Constrained Language Mode / App Control | Skip at home | n/a | Strong, but high maintenance for one user |
| AllSigned with self-signed scripts | Optional | 30 min setup, then per script | Small gain over RemoteSigned on a single-user machine |

---

## 1. Execution policy

**What it is:** a safety feature that controls whether PowerShell will run script *files* and load profile files. Microsoft describes it as protection against running scripts unintentionally. It is not a security boundary: anyone can type or paste the same commands at the prompt.

| Policy | Behavior |
|---|---|
| Restricted | Individual commands only. No script files |
| AllSigned | Every script must be signed by a trusted publisher, including your own |
| RemoteSigned | Local scripts run. Scripts carrying the Mark of the Web (downloaded) must be signed |
| Unrestricted | Everything runs. Downloaded scripts prompt once |
| Bypass | Nothing blocked, no prompts. Meant for embedding PowerShell in other programs |
| Undefined | No policy at this scope |

**Default:** Microsoft's Windows PowerShell 5.1 documentation gives **Restricted** as the default for Windows clients. Newer documentation and some builds differ **[Moderate]**, so check your machine instead of assuming.

**Scopes, highest precedence first:** MachinePolicy (Group Policy), UserPolicy (Group Policy), Process (this session only), CurrentUser, LocalMachine.

Check (no admin needed):

```powershell
Get-ExecutionPolicy -List
```

Set for all users (elevated PowerShell):

```powershell
Set-ExecutionPolicy RemoteSigned -Scope LocalMachine
```

GUI alternative: Settings > System > For developers > PowerShell. This toggle sets RemoteSigned for **your account only** (CurrentUser scope) **[Moderate]**.

PowerShell 7, if installed, keeps its own LocalMachine setting separate from Windows PowerShell 5.1. Run `Get-ExecutionPolicy -List` in both shells **[Moderate]**.

## 2. Mark of the Web and Unblock-File

Browsers attach a hidden alternate data stream named `Zone.Identifier` to downloaded files. `ZoneId=3` means Internet. RemoteSigned uses this mark to decide which scripts need a signature.

See the mark:

```powershell
Get-Content .\script.ps1 -Stream Zone.Identifier
```

Workflow for a script you downloaded:

1. Open it in a text editor and read all of it.
2. Look for the red flags in section 8.
3. Only then run `Unblock-File .\script.ps1`.

Some archive tools do not copy the mark onto files they extract **[Moderate]**. Treat anything that came from the internet as downloaded, whether or not it is marked.

## 3. Script signing

An Authenticode signature proves **who signed** the file and that it **has not changed since**. It does not prove the script is safe. Malware is sometimes signed with stolen or fraudulently obtained certificates.

Check a signature:

```powershell
Get-AuthenticodeSignature .\script.ps1 | Format-List Status, StatusMessage, SignerCertificate
```

`Valid` means the signature checks out against a trusted certificate. `NotSigned` and `HashMismatch` mean exactly what they say.

Signing your own scripts only matters if you choose AllSigned. On a one-person PC, RemoteSigned plus reading downloaded scripts covers most of the same risk. The extra trade-off: the signing key lives on the same machine, so malware running as you could use it to sign its own scripts.

## 4. Constrained Language Mode (CLM)

CLM blocks the riskier parts of the language: arbitrary .NET calls, `Add-Type`, COM objects. Ordinary cmdlets still work.

Check:

```powershell
$ExecutionContext.SessionState.LanguageMode
```

`FullLanguage` is normal. `ConstrainedLanguage` means App Control for Business (WDAC) or AppLocker is enforcing.

- CLM is only a real control when App Control or AppLocker enforces it. The `__PSLockdownPolicy` environment variable is not a security boundary, so don't rely on it.
- At home, an App Control policy is possible on Windows 11 Pro but costs ongoing maintenance: every new app or tool needs a rule. **Skip it** unless the PC becomes a target worth that effort.

## 5. Logging

**Script Block Logging** records the text of every script block PowerShell runs, including code that was decoded at runtime. Windows PowerShell 5.1 writes it to `Microsoft-Windows-PowerShell/Operational` as **Event ID 4104**. This is your best evidence source if docs/incident-response.md is ever needed.

Enable through the Group Policy editor (Windows 11 Pro, run `gpedit.msc`): Computer Configuration > Administrative Templates > Windows Components > Windows PowerShell > **Turn on PowerShell Script Block Logging** > Enabled.

Or from an elevated PowerShell window:

```powershell
New-Item -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -Force | Out-Null
Set-ItemProperty -Path 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -Name EnableScriptBlockLogging -Type DWord -Value 1
wevtutil sl Microsoft-Windows-PowerShell/Operational /ms:104857600
```

The last line raises the log size to 100 MB so older events are not overwritten in a few days.

PowerShell 7 has a separate policy key (`HKLM:\SOFTWARE\Policies\Microsoft\PowerShellCore\ScriptBlockLogging`) and writes to the `PowerShellCore/Operational` log **[Moderate]**.

Read recent entries:

```powershell
Get-WinEvent -LogName Microsoft-Windows-PowerShell/Operational -FilterXPath '*[System[EventID=4104]]' -MaxEvents 20 |
  Format-List TimeCreated, Message
```

> **Caution:** the log captures anything typed into a command, including tokens and passwords. Never put secrets on a command line. If one ever lands there, rotate it (SECURITY.md section 5).

## 6. PowerShell 2.0

The 2.0 engine has no AMSI, no Script Block Logging and no CLM, so `powershell -Version 2` was a classic way for attackers to skip all three. Microsoft removed PowerShell 2.0 from Windows 11 24H2 starting with the August 2025 update. CHUMPERS runs 25H2, which is built on the same code, so it should be gone.

Confirm (elevated):

```powershell
Get-WindowsOptionalFeature -Online -FeatureName MicrosoftWindowsPowerShellV2Root
```

An error saying the feature is unknown, or `State : Disabled`, are both acceptable results.

## 7. AMSI (Antimalware Scan Interface)

Before PowerShell runs a script block, it hands the content (after any decoding) to the registered antivirus through AMSI. This covers pasted commands as well as script files, so it is the layer that still applies when execution policy does not. Bitdefender is the active antivirus on CHUMPERS. Keep its advanced threat protection shields on **[Moderate: confirm AMSI support in Bitdefender's settings or documentation]**.

## 8. The paste habit (highest value)

Pasting skips execution policy by design. Attackers exploit exactly this. A fake "verify you are human" page copies a command to your clipboard, then tells you to press **Win+R**, **Ctrl+V**, **Enter**. The command downloads and runs malware in a hidden window.

Rules:

1. Never run a command because a web page, email, chat message, ad, or video told you to.
2. Read every command before you run it, even from a source you trust.
3. Stop if you see any of these red flags:

| Red flag | What it does |
|---|---|
| `-EncodedCommand`, `-enc`, `-e` followed by a long string | Hides the real command in base64 |
| `iex`, `Invoke-Expression` | Runs text as code |
| `iwr ... \| iex`, `irm ... \| iex`, `curl ... \| powershell` | Downloads code and runs it without saving it |
| `-WindowStyle Hidden`, `-w hidden` | Hides the window from you |
| `-ExecutionPolicy Bypass`, `-ep bypass` | Turns off the file check for that run |
| `mshta`, `rundll32` with a URL | Runs code through other Windows programs |

These are the same patterns the repository's command guard blocks or asks about for Claude Code.

## 9. Quick audit (read-only, no admin)

```powershell
Get-ExecutionPolicy -List
$ExecutionContext.SessionState.LanguageMode
$PSVersionTable.PSVersion
Get-ItemProperty 'HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging' -ErrorAction SilentlyContinue
```

What good looks like:

| Line | Good result |
|---|---|
| LocalMachine | RemoteSigned or AllSigned. Every other scope Undefined |
| LanguageMode | FullLanguage (expected at home) |
| PSVersion | 5.1.x |
| ScriptBlockLogging | `EnableScriptBlockLogging : 1` |

## Sources

- [about_Execution_Policies (PowerShell 5.1), Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-5.1)
- [about_Execution_Policies (PowerShell 7.6), Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.6)
- [Set-ExecutionPolicy, Microsoft Learn](https://learn.microsoft.com/powershell/module/microsoft.powershell.security/set-executionpolicy)
- [PowerShell 2.0 removal from Windows, Microsoft Support](https://support.microsoft.com/en-US/servicing/os/windows/docs/2025/08/powershell-2-0-removal-from-windows)
- [Change PowerShell Script Execution Policy in Windows 11, ElevenForum](https://www.elevenforum.com/t/change-powershell-script-execution-policy-in-windows-11.12879/)
