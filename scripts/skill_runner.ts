import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
