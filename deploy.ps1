<#
  deploy.ps1 — Deploy da galeria Unio88 Vistas para o AWS S3.

  Uso:
    ./deploy.ps1            # sync completo + cache-control no HTML/JS
    ./deploy.ps1 -QuickHtml # atualiza só index.html, localizacao.html e inject.js (rápido)

  Pré-requisitos: AWS CLI instalado e credenciais (aws configure, regiao sa-east-1).
  Os originais em assets/imagens (~130 MB, nao usados pela pagina) nao sobem; use -Originals para incluir.
#>
param([switch]$QuickHtml, [switch]$Originals)

$ErrorActionPreference = 'Stop'
$Bucket = 's3://skylineip/Tour Virtual/unio88/galeria-vistas'
$NoCache = 'no-cache,no-store,must-revalidate'
Set-Location -Path $PSScriptRoot

if (-not (Get-Command aws -ErrorAction SilentlyContinue)) {
  Write-Host 'ERRO: AWS CLI nao encontrado no PATH.' -ForegroundColor Red
  exit 1
}

function Copy-Html($file) {
  Write-Host "  -> $file" -ForegroundColor Cyan
  aws s3 cp $file "$Bucket/$file" --cache-control $NoCache
}

if ($QuickHtml) {
  Copy-Html 'index.html'
  Copy-Html 'localizacao.html'
  Copy-Html 'inject.js'
}
else {
  $ex = @('--exclude', '.git/*', '--exclude', '.claude/*', '--exclude', '*.py', '--exclude', '__pycache__/*', '--exclude', '*.ps1',
          '--exclude', '*.md', '--exclude', '.gitattributes', '--exclude', '.gitignore',
          '--exclude', 'index.src.html', '--exclude', '*.pdf', '--exclude', 'Thumbs.db', '--exclude', '*/Thumbs.db')
  if (-not $Originals) { $ex += @('--exclude', 'assets/imagens/*') }
  aws s3 sync . "$Bucket/" @ex --delete
  Copy-Html 'index.html'
  Copy-Html 'localizacao.html'
  Copy-Html 'inject.js'
}

Write-Host 'Deploy concluido.' -ForegroundColor Green
Write-Host 'https://skylineip.s3.sa-east-1.amazonaws.com/Tour+Virtual/unio88/galeria-vistas/index.html' -ForegroundColor DarkGray
