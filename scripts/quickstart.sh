#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="233"
SKILL_SLUG="fin-management-pnl-cost-center"
REPO_URL="https://github.com/vbc-official/fin-management-pnl-cost-center.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bảng cân đối phát sinh & Sổ cái" "Dữ liệu chi tiết các tài khoản doanh thu (511, 515, 711) và chi phí (632, 641, 642, 635, 811)."
  printf '  - %s: %s\n' "Sơ đồ tổ chức & Đơn vị kinh doanh" "Danh sách các chi nhánh, cửa hàng, dòng sản phẩm hoặc phòng ban cần theo dõi P&L riêng."
  printf '  - %s: %s\n' "Tiêu thức phân bổ chi phí chung" "Diện tích m2, số lượng nhân sự (Headcount), số đơn hàng, doanh thu hoặc giờ máy chạy."
  printf '  - %s: %s\n' "Yêu cầu chỉ tiêu điều hành" "Các tầng lợi nhuận Ban Giám đốc cần xem: Lợi nhuận gộp, Biên đóng góp, EBITDA bộ phận, EBT."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Danh mục mã Trung tâm chi phí và Trung tâm lợi nhuận (Cost Center Chart)."
  printf '%s\n' "2. [ ] Mẫu Báo cáo Management P&L đa tầng (theo từng BU/Kênh và hợp nhất toàn công ty)."
  printf '%s\n' "3. [ ] Tài liệu Quy tắc ánh xạ tài khoản (GL Mapping) và Chính sách phân bổ chi phí chung."
  printf '%s\n' "4. [ ] Bảng đối chiếu khớp số liệu Management P&L với Sổ cái kế toán hằng tháng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
