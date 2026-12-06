<# : Identify-Cable.bat - USB OBD cable identifier (batch + PowerShell in one file)
@echo off
setlocal
set "CID_DIR=%~dp0"
set "CID_SELF=%~f0"
title Identify OBD cable
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=[IO.File]::ReadAllText($env:CID_SELF); Invoke-Expression $s"
echo.
pause
exit /b
#>

# ---------------------------------------------------------------------------
# Identify-Cable: reads the USB identity of a plugged-in OBD cable (chip,
# VID/PID, revision, serial, product string, driver, COM port), optionally runs
# a K-line echo test, and saves a report into that cable's own folder:
#   <master folder>\<cable-id>\units\<date>_<tag>_<COM>.json  (+ .txt)
# and one line per run in <master folder>\units-log.csv
# Read-only on the PC: it changes no drivers or settings.
# ---------------------------------------------------------------------------
$ErrorActionPreference = 'Continue'
$Root = $env:CID_DIR.TrimEnd('\')
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Get-Prop([string]$id, [string]$key) {
    try { (Get-PnpDeviceProperty -InstanceId $id -KeyName $key -ErrorAction Stop).Data } catch { $null }
}

function Get-ChipName([string]$vidHex, [string]$pidHex, [string]$rev, [string]$prod) {
    $k = "$vidHex`:$pidHex"
    if ($k -eq '0403:6001') {
        if ($prod -match 'FT245R') { return 'FTDI FT245R (USB FIFO: feeds an on-board microcontroller, not a plain UART)' }
        if ($prod -match 'FT232R') { return 'FTDI FT232R (FT232RL / FT232RQ)' }
        switch ($rev) {
            '0600'  { return 'FTDI FT232R or FT245R (custom USB name; check the board)' }
            '0400'  { return 'FTDI FT232BM / FT232BL' }
            '0200'  { return 'FTDI FT232AM' }
            default { return 'FTDI FT232 family' }
        }
    }
    $table = @{
        '0403:6015' = 'FTDI FT-X (FT230X / FT231X)'
        '0403:6010' = 'FTDI FT2232'
        '0403:6014' = 'FTDI FT232H'
        '1A86:7523' = 'WCH CH340 (CH340G / CH340T / CH340C)'
        '1A86:5523' = 'WCH CH341'
        '1A86:55D4' = 'WCH CH9102'
        '067B:2303' = 'Prolific PL2303'
        '067B:23A3' = 'Prolific PL2303GC'
        '10C4:EA60' = 'Silicon Labs CP210x'
    }
    if ($table.ContainsKey($k)) { return $table[$k] }
    return 'Unknown USB-serial chip'
}

function Get-Slug([string]$s) {
    $t = ($s.ToLower() -replace '[^a-z0-9]+', '-').Trim('-')
    if (-not $t) { $t = 'other-cable' }
    return $t
}

function Test-Echo([string]$com) {
    $sp = New-Object System.IO.Ports.SerialPort $com, 10400, 'None', 8, 'One'
    $sp.ReadTimeout = 600; $sp.WriteTimeout = 600
    try {
        $sp.Open()
        Start-Sleep -Milliseconds 300
        $sp.DiscardInBuffer()
        [byte[]]$out = 0x55, 0xAA, 0x00, 0xFF, 0x0F, 0xF0, 0x33, 0xCC
        $sp.Write($out, 0, $out.Length)
        $got = New-Object System.Collections.Generic.List[byte]
        $buf = New-Object byte[] 64
        $deadline = (Get-Date).AddMilliseconds(900)
        while ((Get-Date) -lt $deadline -and $got.Count -lt $out.Length) {
            if ($sp.BytesToRead -gt 0) {
                $n = $sp.Read($buf, 0, [Math]::Min($buf.Length, $sp.BytesToRead))
                for ($i = 0; $i -lt $n; $i++) { $got.Add($buf[$i]) }
            } else { Start-Sleep -Milliseconds 20 }
        }
        $sent = ($out | ForEach-Object { $_.ToString('X2') }) -join ' '
        $recv = ($got | ForEach-Object { $_.ToString('X2') }) -join ' '
        if ($recv -eq $sent) { $r = 'pass' } elseif ($got.Count -eq 0) { $r = 'no echo' } else { $r = 'mismatch' }
        return [ordered]@{ baud = 10400; sent = $sent; received = $recv; result = $r }
    } catch {
        return [ordered]@{ baud = 10400; result = 'error'; error = $_.Exception.Message }
    } finally {
        if ($sp.IsOpen) { $sp.Close() }
    }
}

function Test-Elm([string]$com) {
    $tried = New-Object System.Collections.Generic.List[string]
    foreach ($baud in 38400, 9600, 115200) {
        $sp = New-Object System.IO.Ports.SerialPort $com, $baud, 'None', 8, 'One'
        $sp.ReadTimeout = 800; $sp.WriteTimeout = 800
        try {
            $sp.Open()
            Start-Sleep -Milliseconds 200
            $sp.DiscardInBuffer()
            $sp.Write("ATZ`r"); Start-Sleep -Milliseconds 1200
            $txt = $sp.ReadExisting()
            $sp.Write("ATI`r"); Start-Sleep -Milliseconds 400
            $txt += $sp.ReadExisting()
            $clean = (($txt -replace '[^\x20-\x7E]', ' ') -replace '\s+', ' ').Trim()
            if ($clean -match 'ELM\d+|STN\d+|OBDLink|vLinker') {
                return [ordered]@{ result = 'elm'; baud = $baud; reply = $clean }
            }
            if ($clean) { $tried.Add("$baud baud: $clean") } else { $tried.Add("$baud baud: no reply") }
        } catch {
            $tried.Add("$baud baud: error $($_.Exception.Message)")
        } finally {
            if ($sp.IsOpen) { $sp.Close() }
        }
    }
    return [ordered]@{ result = 'no elm'; replies = ($tried -join '; ') }
}

# Known cable models: one folder each inside the master folder.
$models = @(
    [ordered]@{ id = 'kkl-409-clip';  name = 'KKL 409.1 USB cable, clip shell (label "KKL VAG-COM for 409.1")' },
    [ordered]@{ id = 'kkl-409-screw'; name = 'KKL 409.1 USB cable, screw shell with LED (label "VAG KKL")' }
)
# Folders added later by this tool also count as models.
foreach ($f in @(Get-ChildItem -LiteralPath $Root -Directory -ErrorAction SilentlyContinue)) {
    $n = $f.Name
    if ($n -match '^(\.|_)') { continue }
    $exists = $false
    foreach ($m in $models) { if ($m.id -eq $n) { $exists = $true } }
    if (-not $exists) {
        $nm = $n
        $pj = Join-Path $f.FullName 'product.json'
        $rd = Join-Path $f.FullName 'README.md'
        if (Test-Path -LiteralPath $pj) {
            try { $j = [IO.File]::ReadAllText($pj) | ConvertFrom-Json; if ($j.name) { $nm = $j.name } } catch { }
        } elseif (Test-Path -LiteralPath $rd) {
            $first = @([IO.File]::ReadAllLines($rd))[0]
            if ($first -match '^#\s+(.+)') { $nm = $Matches[1] }
        }
        $models += [ordered]@{ id = $n; name = $nm }
    }
}

Write-Host ''
Write-Host '  Identify OBD cable' -ForegroundColor Cyan
Write-Host "  Master folder: $Root"
Write-Host ''

# Find USB serial devices: anything with a COM port on USB/FTDIBUS, plus known
# USB-serial chips whose driver is missing (no COM port yet).
$known = 'VID_(0403|1A86|067B|10C4)'
$all = @(Get-PnpDevice -PresentOnly -ErrorAction SilentlyContinue)
$cands = @($all | Where-Object {
    $_.InstanceId -match '^(USB|FTDIBUS)\\VID_' -and (
        ($_.FriendlyName -match '\(COM\d+\)') -or
        ($_.Status -ne 'OK' -and $_.InstanceId -match $known))
})
if ($cands.Count -eq 0) {
    $cands = @($all | Where-Object { $_.InstanceId -match "^USB\\$known" })
}
if ($cands.Count -eq 0) {
    Write-Host '  No USB serial cable found.' -ForegroundColor Yellow
    Write-Host '  Check the cable is plugged in, then look in Device Manager for a yellow "!" (driver missing).'
    return
}

$i = 0
foreach ($d in $cands) {
    $i++
    Write-Host ("  [{0}] {1}   ({2})" -f $i, $d.FriendlyName, $d.Status)
}
$pick = $cands
if ($cands.Count -gt 1) {
    $ans = Read-Host '  Several devices found. Number to identify, or Enter for all'
    if ($ans -match '^\d+$' -and [int]$ans -ge 1 -and [int]$ans -le $cands.Count) { $pick = @($cands[[int]$ans - 1]) }
}

foreach ($d in $pick) {
    $id = $d.InstanceId
    $com = $null
    if ($d.FriendlyName -match '\((COM\d+)\)') { $com = $Matches[1] }
    $vidHex = $null; $pidHex = $null
    if ($id -match 'VID_([0-9A-Fa-f]{4})[&+]PID_([0-9A-Fa-f]{4})') { $vidHex = $Matches[1].ToUpper(); $pidHex = $Matches[2].ToUpper() }

    # USB-level device (FTDI puts the COM port on a child of the USB device)
    $usbId = $id
    if ($id -like 'FTDIBUS\*') { $p = Get-Prop $id 'DEVPKEY_Device_Parent'; if ($p) { $usbId = $p } }
    $hwIds = @(Get-Prop $usbId 'DEVPKEY_Device_HardwareIds' | Where-Object { $_ })
    $rev = $null
    foreach ($h in $hwIds) { if ($h -match 'REV_([0-9A-Fa-f]{4})') { $rev = $Matches[1].ToUpper(); break } }
    $serial = $null
    $seg = ($usbId -split '\\')[2]
    if ($seg -and $seg -notmatch '&') { $serial = $seg }

    $productString = Get-Prop $usbId 'DEVPKEY_Device_BusReportedDeviceDesc'
    $chip = Get-ChipName $vidHex $pidHex $rev $productString
    $probCode = Get-Prop $id 'DEVPKEY_Device_ProblemCode'
    $probTable = @{
        1  = 'not configured'
        10 = 'device cannot start'
        18 = 'driver needs reinstalling'
        22 = 'device is disabled'
        24 = 'device not present or not working'
        28 = 'driver not installed'
        31 = 'driver could not load'
        43 = 'Windows stopped the device after it reported a problem'
        52 = 'driver signature could not be verified'
    }
    $probText = $null
    if ($probCode) { $probText = $probTable[[int]$probCode]; if (-not $probText) { $probText = 'see Device Manager' } }
    $driverDate = Get-Prop $id 'DEVPKEY_Device_DriverDate'
    if ($driverDate -is [datetime]) { $driverDate = $driverDate.ToString('yyyy-MM-dd') }

    $notes = New-Object System.Collections.Generic.List[string]
    if ($serial -eq 'A50285BI') { $notes.Add('Serial A50285BI is shared by many counterfeit FT232RL chips: treat this as a likely clone.') }
    if ($vidHex -eq '1A86') { $notes.Add('CH340 chips carry no serial number: put your own tag on each unit to tell them apart.') }
    if ($vidHex -eq '0403') { $notes.Add('FTDI chip: works with software that needs the FTDI driver (some K-line flashing tools need this).') }
    if ($vidHex -eq '0403' -and $productString -and $productString -notmatch '^(FT232R USB UART|FT245R USB FIFO|USB Serial Converter|USB <-> Serial)') { $notes.Add("Custom USB name '$productString' stored in the chip's EEPROM: the tool's own software may look for this name.") }
    if ($vidHex -eq '1A86' -or $vidHex -eq '067B' -or $vidHex -eq '10C4') { $notes.Add('Not FTDI: plain COM-port software only; tools that need the FTDI D2XX driver will not see it.') }
    if (-not $com) { $notes.Add('No COM port: the driver is missing or not loaded. Install the chip vendor driver, then run this again.') }
    if ($probCode -eq 28 -and $vidHex -eq '0403') { $notes.Add('Fix: Device Manager > right-click the FT232R device > Update driver > Search automatically, or install the FTDI VCP driver from ftdichip.com (Drivers > VCP Drivers > Windows setup executable).') }
    if ($probCode -eq 28 -and $vidHex -eq '1A86') { $notes.Add('Fix: install the WCH CH340/CH341 serial driver (CH341SER) from wch-ic.com, or Device Manager > Update driver > Search automatically.') }
    if (($probCode -eq 10 -or $probCode -eq 43) -and $vidHex -eq '0403') { $notes.Add('The FTDI driver loaded but the chip would not start. Try another USB port; if it persists, it can be a chip/driver mismatch, which is reported with some clone FT232R chips.') }

    Write-Host ''
    Write-Host ("  Device:   {0}" -f $d.FriendlyName) -ForegroundColor Cyan
    Write-Host ("  Chip:     {0}   (VID {1}  PID {2}  REV {3})" -f $chip, $vidHex, $pidHex, $rev)
    Write-Host ("  Serial:   {0}" -f $(if ($serial) { $serial } else { 'none in hardware' }))
    Write-Host ("  COM port: {0}" -f $(if ($com) { $com } else { 'none' }))
    if ($probCode) { Write-Host ("  Problem:  code {0} - {1}" -f $probCode, $probText) -ForegroundColor Yellow }
    foreach ($nt in $notes) { Write-Host ("  Note:     {0}" -f $nt) }
    Write-Host ''

    # Which cable model is this?
    $k = 0
    foreach ($m in $models) { $k++; Write-Host ("  {0}) {1}" -f $k, $m.name) }
    Write-Host ("  {0}) New cable type (type a short name)" -f ($k + 1))
    $sel = Read-Host '  Which cable is this'
    $model = $null
    if ($sel -match '^\d+$' -and [int]$sel -ge 1 -and [int]$sel -le $models.Count) {
        $model = $models[[int]$sel - 1]
    } else {
        $nm = Read-Host '  Short name for the new cable type (e.g. "ELM327 USB blue")'
        $model = [ordered]@{ id = (Get-Slug $nm); name = $nm }
        $models += $model
    }
    $tag = Read-Host '  Unit tag (your sticker or a number like A1; Enter to skip)'
    $tag = ($tag -replace '[^A-Za-z0-9_-]', '')

    $elm = $null
    if ($com) {
        $q = Read-Host '  Check for an ELM327 chip (sends ATZ / ATI at 38400, 9600, 115200 baud)? [y/N]'
        if ($q -match '^[yY]') {
            $elm = Test-Elm $com
            if ($elm.result -eq 'elm') { Write-Host ("  ELM327: yes - {0} at {1} baud" -f $elm.reply, $elm.baud) -ForegroundColor Green }
            else { Write-Host ("  ELM327: no ({0})" -f $elm.replies) }
        }
    }

    $echo = $null
    if ($com) {
        $e = Read-Host '  Run the K-line echo test? Needs 12 V on OBD pin 16: plug into a car with the ignition OFF, or a 12 V supply. [y/N]'
        if ($e -match '^[yY]') {
            $echo = Test-Echo $com
            Write-Host ("  Echo test: {0}" -f $echo.result) -ForegroundColor $(if ($echo.result -eq 'pass') { 'Green' } else { 'Yellow' })
            if ($echo.result -eq 'no echo') { Write-Host '  (No echo usually means no 12 V on pin 16, or a dead K-line driver.)' }
        }
    }

    $os = Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue
    $winText = $null
    if ($os) { $winText = "$($os.Caption) $($os.Version)" }
    $manufacturer  = Get-Prop $id 'DEVPKEY_Device_Manufacturer'
    $location      = Get-Prop $usbId 'DEVPKEY_Device_LocationInfo'
    $drvProvider   = Get-Prop $id 'DEVPKEY_Device_DriverProvider'
    $drvVersion    = Get-Prop $id 'DEVPKEY_Device_DriverVersion'
    $report = [ordered]@{
        schema     = 'obd-store-unit-report/1'
        recorded   = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')
        model_id   = $model.id
        model_name = $model.name
        unit_tag   = $tag
        com_port   = $com
        status     = "$($d.Status)"
        problem    = [ordered]@{ code = $probCode; text = $probText }
        usb        = [ordered]@{
            vid            = $vidHex
            pid            = $pidHex
            rev            = $rev
            chip           = $chip
            serial         = $serial
            product_string = $productString
            friendly_name  = $d.FriendlyName
            manufacturer   = $manufacturer
            location       = $location
            instance_id    = $usbId
            hardware_ids   = $hwIds
        }
        driver     = [ordered]@{
            provider         = $drvProvider
            version          = $drvVersion
            date             = $driverDate
            port_instance_id = $id
        }
        echo_test  = $echo
        elm_test   = $elm
        notes      = @($notes)
        windows    = $winText
    }

    $dir = Join-Path (Join-Path $Root $model.id) 'units'
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $base = (Get-Date -Format 'yyyyMMdd-HHmmss')
    if ($tag) { $base += "_$tag" }
    if ($com) { $base += "_$com" }
    $json = $report | ConvertTo-Json -Depth 6
    [IO.File]::WriteAllText((Join-Path $dir "$base.json"), $json, $Utf8)

    $echoText = 'not run'
    if ($echo) { $echoText = $echo.result }
    $txt = @(
        "Cable:    $($model.name)"
        "Recorded: $($report.recorded)"
        "Unit tag: $tag"
        "Chip:     $chip  (VID $vidHex  PID $pidHex  REV $rev)"
        "Serial:   $serial"
        "Product:  $($report.usb.product_string)"
        "COM port: $com"
        "Status:   $($d.Status) $(if ($probCode) { "(code $probCode - $probText)" })"
        "Driver:   $($report.driver.provider) $($report.driver.version) ($driverDate)"
        "Echo:     $echoText"
        "ELM327:   $(if ($elm) { if ($elm.result -eq 'elm') { "$($elm.reply) at $($elm.baud) baud" } else { "no ($($elm.replies))" } } else { 'not checked' })"
        ''
    ) + @($notes | ForEach-Object { "Note: $_" })
    [IO.File]::WriteAllLines((Join-Path $dir "$base.txt"), [string[]]$txt, $Utf8)

    $log = Join-Path $Root 'units-log.csv'
    if (-not (Test-Path -LiteralPath $log)) {
        [IO.File]::WriteAllText($log, "recorded,model_id,unit_tag,com_port,vid,pid,rev,chip,serial,product_string,driver_provider,driver_version,echo_result,elm_result`r`n", $Utf8)
    }
    $cells = @($report.recorded, $model.id, $tag, $com, $vidHex, $pidHex, $rev, $chip, $serial,
               $report.usb.product_string, $report.driver.provider, $report.driver.version,
               $(if ($echo) { $echo.result } else { '' }),
               $(if ($elm) { $elm.result } else { '' })) | ForEach-Object { '"' + ("$_" -replace '"', '""') + '"' }
    [IO.File]::AppendAllText($log, (($cells -join ',') + "`r`n"), $Utf8)

    Write-Host ''
    Write-Host ("  Saved: {0}\{1}.json" -f $dir, $base) -ForegroundColor Green
}
Write-Host ''
Write-Host '  Done. Plug in the next cable and run this again.'
