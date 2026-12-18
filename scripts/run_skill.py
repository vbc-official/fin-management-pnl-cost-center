#!/usr/bin/env python3
"""Python runner and input validator for fin-management-pnl-cost-center."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "233",
  "slug": "fin-management-pnl-cost-center",
  "title": "Thiết kế Báo cáo Lãi/Lỗ quản trị (Management P&L) theo trung tâm chi phí",
  "description": "Chuyển đổi báo cáo tài chính thuế truyền thống thành hệ thống Báo cáo Kết quả kinh doanh quản trị (Management P&L) phân tách theo từng trung tâm lợi nhuận (Profit Center) và trung tâm chi phí (Cost Center) phục vụ điều hành.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Bảng cân đối phát sinh & Sổ cái",
      "detail": "Dữ liệu chi tiết các tài khoản doanh thu (511, 515, 711) và chi phí (632, 641, 642, 635, 811)."
    },
    {
      "field": "Sơ đồ tổ chức & Đơn vị kinh doanh",
      "detail": "Danh sách các chi nhánh, cửa hàng, dòng sản phẩm hoặc phòng ban cần theo dõi P&L riêng."
    },
    {
      "field": "Tiêu thức phân bổ chi phí chung",
      "detail": "Diện tích m2, số lượng nhân sự (Headcount), số đơn hàng, doanh thu hoặc giờ máy chạy."
    },
    {
      "field": "Yêu cầu chỉ tiêu điều hành",
      "detail": "Các tầng lợi nhuận Ban Giám đốc cần xem: Lợi nhuận gộp, Biên đóng góp, EBITDA bộ phận, EBT."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết kế sơ đồ Trung tâm chi phí và Trung tâm lợi nhuận",
      "actions": [
        "Phân loại rõ các đơn vị tạo doanh thu trực tiếp (Profit Centers: Cửa hàng, Kênh bán, BU) và các bộ phận hỗ trợ (Cost Centers: HR, Kế toán, IT, Pháp chế).",
        "Đặt mã định danh (Cost Center Code) thống nhất để hạch toán ngay từ khâu đề nghị thanh toán và hóa đơn đầu vào."
      ]
    },
    {
      "stepTitle": "Cấu trúc lại mẫu Management P&L đa tầng",
      "actions": [
        "Sắp xếp các dòng chi phí theo bản chất kinh tế và khả năng kiểm soát thay vì gộp chung vào TK 641/642.",
        "Thiết kế các tầng lợi nhuận rõ ràng: Doanh thu thuần -> Lợi nhuận gộp -> Chi phí trực tiếp bộ phận -> Biên đóng góp bộ phận (Segment Contribution) -> Chi phí chung phân bổ -> EBITDA -> Lợi nhuận trước thuế."
      ]
    },
    {
      "stepTitle": "Xây dựng quy tắc phân bổ chi phí gián tiếp (Overhead Allocation)",
      "actions": [
        "Tách rạch ròi Chi phí trực tiếp (Direct Costs) gắn thẳng vào từng BU và Chi phí dùng chung (Shared Overhead).",
        "Chọn tiêu thức phân bổ sát thực tế nhất cho từng khoản mục (ví dụ: tiền thuê văn phòng theo m2/Headcount, chi phí IT theo số tài khoản, chi phí kho vận theo số đơn/m3)."
      ]
    },
    {
      "stepTitle": "Thiết lập bảng ánh xạ (GL-to-Management Mapping) và đối chiếu",
      "actions": [
        "Xây dựng bảng ánh xạ tự động từ tài khoản kế toán (VAS) sang mã dòng trên Management P&L.",
        "Thực hiện bước đối chiếu (Reconciliation) hàng tháng để đảm bảo Tổng lợi nhuận trên Management P&L khớp 100% với Báo cáo tài chính kế toán."
      ]
    },
    {
      "stepTitle": "Triển khai báo cáo hàng tháng và đánh giá hiệu suất bộ phận",
      "actions": [
        "Đánh giá trưởng bộ phận kinh doanh dựa trên Biên đóng góp bộ phận (trước khi phân bổ chi phí trụ sở) để đảm bảo công bằng.",
        "Đánh giá trưởng Cost Center dựa trên mức tuân thủ ngân sách chi phí và SLA dịch vụ nội bộ."
      ]
    }
  ],
  "rules": [
    "Biên đóng góp bộ phận (Segment Contribution) = Doanh thu thuần bộ phận - Giá vốn bộ phận - Chi phí vận hành trực tiếp kiểm soát được bởi bộ phận.",
    "EBITDA = Lợi nhuận hoạt động (EBIT) + Khấu hao TSCĐ & Phân bổ CCDC.",
    "Nguyên tắc kiểm soát: Không đánh giá KPI của trưởng chi nhánh dựa trên phần chi phí trụ sở chính mà họ không có quyền quyết định."
  ],
  "pitfalls": [
    "Phân bổ toàn bộ chi phí trụ sở theo tỷ lệ doanh thu một cách máy móc, khiến đơn vị bán tốt bị gánh chi phí nặng và mất động lực.",
    "Thay đổi tiêu thức phân bổ liên tục qua các tháng làm đứt gãy dữ liệu so sánh xu hướng theo thời gian.",
    "Số liệu Management P&L không đối chiếu khớp với sổ kế toán tổng hợp, dẫn đến hai bản báo cáo lệch nhau khi họp Hội đồng quản trị."
  ],
  "checklist": [
    "Danh mục mã Trung tâm chi phí và Trung tâm lợi nhuận (Cost Center Chart).",
    "Mẫu Báo cáo Management P&L đa tầng (theo từng BU/Kênh và hợp nhất toàn công ty).",
    "Tài liệu Quy tắc ánh xạ tài khoản (GL Mapping) và Chính sách phân bổ chi phí chung.",
    "Bảng đối chiếu khớp số liệu Management P&L với Sổ cái kế toán hằng tháng."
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
