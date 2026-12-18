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
