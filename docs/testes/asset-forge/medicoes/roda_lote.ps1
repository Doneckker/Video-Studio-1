param($Lote,$Saida,$Nome,[switch]$Forca)
$t=Split-Path (Split-Path $MyInvocation.MyCommand.Path); $a="$t\codigo\comfyui-text-to-3d-mcp-main"; $v="$t\ComfyUI\venv\Scripts\python.exe"; $log="$t\medicoes\vram_$Nome.csv"
$mon=Start-Process nvidia-smi -ArgumentList '--query-gpu=timestamp,memory.used,utilization.gpu','--format=csv,noheader,nounits','-lms','500' -RedirectStandardOutput $log -WindowStyle Hidden -PassThru
$ini=Get-Date; $arg=@("$a\forge.py",'batch',$Lote,'--project',$t,'--out',$Saida); if ($Forca) { $arg+='--force' }
$txt=(& $v $arg) -join "`n"; $cod=$LASTEXITCODE; $seg=((Get-Date)-$ini).TotalSeconds; Stop-Process -Id $mon.Id; [IO.File]::WriteAllText("$t\medicoes\$Nome.json",$txt)
"forge saiu com $cod em $([math]::Round($seg)) s; VRAM maxima na placa: $((Get-Content $log | ForEach-Object { [int]($_.Split(',')[1]) } | Measure-Object -Maximum).Maximum) MiB"
$j=$txt | ConvertFrom-Json; $r=if ($j -is [array]) {$j} elseif ($j.PSObject.Properties["results"]) {$j.results} else {@($j)}
$r | ForEach-Object { "$($_.name) | $($_.status) | imagem $($_.seconds)s | modelo $($_.timings.model_s)s | tri $($_.mesh.triangles) | pecas $($_.mesh.loose_pieces) | $($_.problems -join '; ') $($_.error) $($_.preview_error)" }