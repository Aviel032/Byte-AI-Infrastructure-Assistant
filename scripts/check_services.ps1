# Byte - AI Infrastructure Assistant
# Windows Service Health Check
# Author: Aviel Larea

$services = @("DNS", "DHCPServer", "NTDS")

$results = foreach ($service in $services) {
    try {
        $status = Get-Service -Name $service -ErrorAction Stop

        [PSCustomObject]@{
            Service = $status.Name
            Status  = $status.Status.ToString()
        }
    }
    catch {
        [PSCustomObject]@{
            Service = $service
            Status  = "Unknown"
        }
    }
}

$results | ConvertTo-Json
