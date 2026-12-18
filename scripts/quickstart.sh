#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="303"
SKILL_SLUG="fnb-menu-engineering-profit-matrix"
REPO_URL="https://github.com/vbc-official/fnb-menu-engineering-profit-matrix.git"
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
  printf '  - %s: %s\n' "Dữ liệu bán hàng theo món (PMIX)" "Số lượng bán ra của từng món trong cùng 1 nhóm thực đơn (ví dụ nhóm Món chính, Khai vị, Đồ uống) trong kỳ 30-90 ngày."
  printf '  - %s: %s\n' "Giá bán & giá vốn từng món" "Giá bán chưa VAT và giá vốn chuẩn (Recipe Cost) của từng món để tính Contribution Margin."
  printf '  - %s: %s\n' "Sơ đồ thiết kế menu hiện tại" "Hình ảnh hoặc file PDF thực đơn hiện tại để đánh giá vị trí đặt món, hình ảnh và mô tả."
  printf '  - %s: %s\n' "Mục tiêu kinh doanh" "Mục tiêu tăng giá trị đơn hàng trung bình (AOV) hay tinh gọn bếp để giảm chi phí tồn kho và nhân sự."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính phân tích Menu Engineering đầy đủ 4 góc phần tư cho từng nhóm thực đơn."
  printf '%s\n' "2. [ ] Danh sách khuyến nghị hành động cụ thể cho từng món (Giữ nguyên / Tăng giá / Giảm định lượng / Đổi tên / Loại bỏ)."
  printf '%s\n' "3. [ ] Sơ đồ wireframe gợi ý bố cục vị trí các món trên thực đơn mới dựa trên tâm lý thị giác."
  printf '%s\n' "4. [ ] Kế hoạch truyền thông nội bộ (Briefing) giúp nhân viên phục vụ nắm rõ các món Stars và Puzzles cần đẩy bán."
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
