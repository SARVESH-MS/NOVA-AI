$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$models = Join-Path $root 'data\models'
$paths = @{
  'Piper voice' = Join-Path $models 'piper\en_US-lessac-medium.onnx'
  'Piper config' = Join-Path $models 'piper\en_US-lessac-medium.onnx.json'
  'Whisper model cache' = Join-Path $models 'whisper'
  'Embedding model cache' = Join-Path $models 'embeddings\all-MiniLM-L6-v2'
  'Wake-word model' = Join-Path $models 'wake_word\nova.tflite'
}

@('piper','whisper','embeddings','wake_word') | ForEach-Object { New-Item -ItemType Directory -Force -Path (Join-Path $models $_) | Out-Null }
Write-Host "NOVA local model status:" -ForegroundColor Cyan
foreach ($entry in $paths.GetEnumerator()) {
  $found = if ($entry.Key -like '*cache') { (Test-Path $entry.Value) -and @(Get-ChildItem -LiteralPath $entry.Value -Force -ErrorAction SilentlyContinue).Count -gt 0 } else { Test-Path $entry.Value }
  if ($found) { Write-Host "[OK] $($entry.Key) found" -ForegroundColor Green }
  else { Write-Host "[MISSING] $($entry.Key): $($entry.Value)" -ForegroundColor Yellow }
}
Write-Host "This script never downloads models. Copy licensed local model files to the displayed paths." -ForegroundColor Cyan
