<#
.SYNOPSIS
PowerShell runner for standalone skill repository fin-management-pnl-cost-center.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fin-management-pnl-cost-center'
)

$ErrorActionPreference = 'Stop'
$SkillId = '233'
$SkillSlug = 'fin-management-pnl-cost-center'
$RepoUrl = 'https://github.com/vbc-official/fin-management-pnl-cost-center.git'

$RequiredInputs = @(
    @{ Field = 'Bảng cân đối phát sinh & Sổ cái'; Detail = 'Dữ liệu chi tiết các tài khoản doanh thu (511, 515, 711) và chi phí (632, 641, 642, 635, 811).' },
    @{ Field = 'Sơ đồ tổ chức & Đơn vị kinh doanh'; Detail = 'Danh sách các chi nhánh, cửa hàng, dòng sản phẩm hoặc phòng ban cần theo dõi P&L riêng.' },
    @{ Field = 'Tiêu thức phân bổ chi phí chung'; Detail = 'Diện tích m2, số lượng nhân sự (Headcount), số đơn hàng, doanh thu hoặc giờ máy chạy.' },
    @{ Field = 'Yêu cầu chỉ tiêu điều hành'; Detail = 'Các tầng lợi nhuận Ban Giám đốc cần xem: Lợi nhuận gộp, Biên đóng góp, EBITDA bộ phận, EBT.' }
)
$Checklist = @(
    'Danh mục mã Trung tâm chi phí và Trung tâm lợi nhuận (Cost Center Chart).',
    'Mẫu Báo cáo Management P&L đa tầng (theo từng BU/Kênh và hợp nhất toàn công ty).',
    'Tài liệu Quy tắc ánh xạ tài khoản (GL Mapping) và Chính sách phân bổ chi phí chung.',
    'Bảng đối chiếu khớp số liệu Management P&L với Sổ cái kế toán hằng tháng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế Báo cáo Lãi/Lỗ quản trị (Management P&L) theo trung tâm chi phí'
            Category = 'Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
