#!/usr/bin/env python3
"""Python runner and input validator for fnb-menu-engineering-profit-matrix."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "303",
  "slug": "fnb-menu-engineering-profit-matrix",
  "title": "Tối ưu thực đơn theo ma trận Menu Engineering (Ngôi sao - Ngựa thồ - Chó mực)",
  "description": "Phân tích dữ liệu bán hàng và lợi nhuận gộp từng món ăn theo mô hình ma trận Menu Engineering (Kasavana & Smith) để phân loại 4 nhóm món (Stars, Plowhorses, Puzzles, Dogs) và tái thiết kế thực đơn nhằm tăng lợi nhuận ròng nhà hàng.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Dữ liệu bán hàng theo món (PMIX)",
      "detail": "Số lượng bán ra của từng món trong cùng 1 nhóm thực đơn (ví dụ nhóm Món chính, Khai vị, Đồ uống) trong kỳ 30-90 ngày."
    },
    {
      "field": "Giá bán & giá vốn từng món",
      "detail": "Giá bán chưa VAT và giá vốn chuẩn (Recipe Cost) của từng món để tính Contribution Margin."
    },
    {
      "field": "Sơ đồ thiết kế menu hiện tại",
      "detail": "Hình ảnh hoặc file PDF thực đơn hiện tại để đánh giá vị trí đặt món, hình ảnh và mô tả."
    },
    {
      "field": "Mục tiêu kinh doanh",
      "detail": "Mục tiêu tăng giá trị đơn hàng trung bình (AOV) hay tinh gọn bếp để giảm chi phí tồn kho và nhân sự."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân nhóm thực đơn và tổng hợp dữ liệu Product Mix (PMIX)",
      "actions": [
        "Chia thực đơn thành các nhóm có cùng vai trò cạnh tranh (Khai vị, Món chính, Lẩu/Nướng, Tráng miệng, Đồ uống) vì không thể so sánh trực tiếp độ phổ biến của nước suối với món bít tết.",
        "Xuất báo cáo số lượng bán (Units Sold), Giá bán chưa VAT và Giá vốn chuẩn cho từng món trong kỳ phân tích."
      ]
    },
    {
      "stepTitle": "Tính ngưỡng chuẩn độ phổ biến (Popularity) và lãi gộp bình quân (Weighted CM)",
      "actions": [
        "Tính Lãi gộp đơn vị (Item CM = Giá bán - Giá vốn) và Tổng lãi gộp của từng món (Total CM = Item CM x Số lượng bán).",
        "Xác định 2 đường ranh giới của ma trận: Ngưỡng Lãi gộp bình quân (Average CM = Tổng CM toàn nhóm / Tổng số lượng bán) và Ngưỡng Độ phổ biến chuẩn (70% x 100% / Số món trong nhóm)."
      ]
    },
    {
      "stepTitle": "Phân loại từng món vào 4 ô ma trận Menu Engineering",
      "actions": [
        "Gắn nhãn cho từng món: Stars (Bán chạy + Lãi cao), Plowhorses (Bán chạy + Lãi thấp), Puzzles (Bán chậm + Lãi cao), Dogs (Bán chậm + Lãi thấp).",
        "Kiểm tra chéo các món thuộc nhóm Plowhorses xem có đang kéo tỷ lệ Food Cost chung của quán lên cao quá mức không."
      ]
    },
    {
      "stepTitle": "Đề xuất chiến lược hành động cho từng nhóm món",
      "actions": [
        "Stars: Giữ nguyên công thức và chất lượng, đặt ở vị trí 'Điểm vàng' (Golden Triangle) trên menu và đào tạo nhân viên ưu tiên giới thiệu.",
        "Plowhorses: Tăng nhẹ giá bán nếu khách ít nhạy cảm giá, hoặc điều chỉnh nhẹ định lượng/topping đi kèm để tăng lãi gộp mà vẫn giữ độ hút khách.",
        "Puzzles: Đổi tên món hấp dẫn hơn, viết mô tả gợi vị giác, thêm ảnh chụp đẹp, đưa vào combo hoặc giảm nhẹ giá để kích cầu.",
        "Dogs: Mạnh dạn cắt bỏ khỏi menu để giảm tồn kho và áp lực bếp, trừ khi là món bắt buộc phải có cho trẻ em hoặc khách ăn kiêng."
      ]
    },
    {
      "stepTitle": "Tái thiết kế bố cục thực đơn và theo dõi sau 30 ngày",
      "actions": [
        "Sắp xếp lại vị trí các món trên menu mới: đóng khung nổi bật 1-2 món Stars mỗi trang, bỏ ký hiệu tiền tệ rườm rà, tránh xếp cột giá thẳng hàng để khách không chọn món rẻ nhất.",
        "Đo lường lại Product Mix sau 30 ngày áp dụng menu mới để đánh giá mức tăng của Lãi gộp bình quân trên mỗi khách hàng."
      ]
    }
  ],
  "rules": [
    "Lãi gộp đơn vị (CM) = Giá bán chưa VAT - Giá vốn nguyên liệu (Recipe Cost).",
    "Ngưỡng Lãi gộp chuẩn = Tổng Lãi gộp của cả nhóm / Tổng số lượng món bán ra của cả nhóm.",
    "Ngưỡng Độ phổ biến chuẩn (Menu Mix Threshold %) = (100% / Số lượng món trong nhóm) x 70%.",
    "Quy tắc phân loại: Cao hơn hoặc bằng ngưỡng là High, thấp hơn ngưỡng là Low; kết hợp 2 trục để xếp vào Stars (High-High), Plowhorses (High Pop - Low CM), Puzzles (Low Pop - High CM), Dogs (Low-Low)."
  ],
  "pitfalls": [
    "Gộp chung đồ uống, món ăn nhẹ và món chính vào cùng một bảng ma trận khiến các món giá rẻ có số lượng bán cao làm lệch hoàn toàn ngưỡng trung bình.",
    "Chỉ nhìn vào Food Cost % mà bỏ qua Contribution Margin bằng tiền (ví dụ: món bò bít tết Food Cost 40% lãi 150.000đ mang lại tiền mặt tốt hơn món khoai tây chiên Food Cost 15% lãi 25.000đ).",
    "Cắt bỏ toàn bộ món Dogs một cách máy móc mà không xem xét vai trò món mồi hoặc món đi kèm thiết yếu cho nhóm khách gia đình."
  ],
  "checklist": [
    "Bảng tính phân tích Menu Engineering đầy đủ 4 góc phần tư cho từng nhóm thực đơn.",
    "Danh sách khuyến nghị hành động cụ thể cho từng món (Giữ nguyên / Tăng giá / Giảm định lượng / Đổi tên / Loại bỏ).",
    "Sơ đồ wireframe gợi ý bố cục vị trí các món trên thực đơn mới dựa trên tâm lý thị giác.",
    "Kế hoạch truyền thông nội bộ (Briefing) giúp nhân viên phục vụ nắm rõ các món Stars và Puzzles cần đẩy bán."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
