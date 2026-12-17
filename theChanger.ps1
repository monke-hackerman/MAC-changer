param (
    [string]$AdapterName,
    [string]$MacAddress
)

Set-NetAdapterAdvancedProperty -Name $AdapterName -RegistryKeyword "NetworkAddress" -RegistryValue $MacAddress
Restart-NetAdapter -Name $AdapterName