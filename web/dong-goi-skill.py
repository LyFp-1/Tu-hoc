#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WEB NEBULA — ĐÓNG GÓI SKILL KỸ NĂNG WEB CHO SẾP ĐOÀN VĂN THỊNH
Chạy:  python3 dong-goi-skill.py
Ra:    thư mục web-nebula/ + web-nebula-skill.zip  (Agent Skill hoàn chỉnh)
Chỉ dùng thư viện chuẩn Python 3.8+. Không cần mạng.
"""
import argparse, json, sys, zipfile
from pathlib import Path

# ============================ DỮ LIỆU GỐC ============================
# LV: (tên, slug, icon, châm ngôn)
LV = [
 ("Nền tảng Web", "nen-tang", "🌐", "Web vận hành thế nào"),
 ("CSS hiện đại", "css-hien-dai", "🎨", "Dàn trang & chuyển động"),
 ("JavaScript cốt lõi", "js-cot-loi", "⚡", "Ngôn ngữ của trình duyệt"),
 ("JavaScript nâng cao", "js-nang-cao", "🧠", "Hiểu sâu để code chắc"),
 ("Công cụ & Quy trình", "cong-cu", "🛠️", "Quy trình chuyên nghiệp"),
 ("Framework & Kiến trúc", "framework", "⚛️", "Ứng dụng quy mô lớn"),
 ("Backend & API", "backend", "🗄️", "Dữ liệu & bảo mật"),
 ("Chất lượng & Vận hành", "van-hanh", "🚀", "Chuẩn production"),
]
# SK: (lv, tên, tóm tắt, 4 ý chính, code, 2 câu hỏi, 2 thẻ)
SK = [
(0,"Internet & HTTP","Web là cuộc trò chuyện client–server qua giao thức HTTP.",
 ["DNS phân giải tên miền thành địa chỉ IP","Trình duyệt gửi request, server trả response kèm status code","HTTPS = HTTP + TLS mã hoá chống nghe lén","Status: 200 OK, 201 tạo mới, 301 chuyển vĩnh viễn, 404 không thấy, 500 lỗi server"],
 "GET /api/users HTTP/1.1\nHost: example.com\n\nHTTP/1.1 200 OK\nContent-Type: application/json",
 [("Mã 401 nghĩa là gì?",["Chưa xác thực","Không đủ quyền","Không tìm thấy","Lỗi server"],0,"401 là chưa đăng nhập/xác thực; 403 mới là đã xác thực nhưng không đủ quyền."),
  ("DNS làm nhiệm vụ gì?",["Mã hoá dữ liệu","Phân giải tên miền → IP","Nén ảnh","Lưu cookie"],1,"DNS như danh bạ Internet: dịch ten-mien.com thành địa chỉ IP để máy tính kết nối.")],
 [("HTTPS bảo vệ điều gì?","Mã hoá đường truyền bằng TLS, chống nghe lén và giả mạo."),("HTTPS có bắt buộc để chạy web không?","Không bắt buộc nhưng là chuẩn hiện nay; nhiều API (camera, service worker) yêu cầu HTTPS.")]),
(0,"HTML ngữ nghĩa","Cấu trúc nội dung bằng thẻ đúng nghĩa, không phải div chồng div.",
 ["header, nav, main, article, section, footer mô tả vai trò vùng","Một h1 mỗi trang, heading đi theo cấp bậc không nhảy cóc","img cần alt; form cần label gắn với input","Ngữ nghĩa giúp SEO và trình đọc màn hình hiểu trang"],
 "<main>\n  <h1>Bài viết</h1>\n  <article>\n    <h2>Mục 1</h2>\n    <p>Nội dung…</p>\n  </article>\n</main>",
 [("Thẻ nào cho nội dung độc lập, tự đủ nghĩa?",["<section>","<article>","<div>","<span>"],1,"article dành cho nội dung độc lập (bài viết, bình luận); section là nhóm theo chủ đề, nên có heading."),
  ("Vì sao img cần alt?",["Để ảnh đẹp hơn","Mô tả ảnh cho screen reader & khi ảnh lỗi","Tăng dung lượng","Bắt buộc để ảnh hiển thị"],1,"alt là văn bản thay thế: người khiếm thị nghe mô tả, ảnh lỗi vẫn còn thông tin.")],
 [("Một trang nên có mấy thẻ main?","Duy nhất một — vùng nội dung chính."),("Thẻ article khác section thế nào?","article tự đủ nghĩa độc lập; section nhóm nội dung theo chủ đề và nên có heading.")]),
(0,"CSS nền tảng","Selector chọn phần tử, cascade quyết định giá trị thắng cuộc.",
 ["Box model: content + padding + border + margin","box-sizing: border-box gộp padding/border vào width","Specificity: inline > id > class > thẻ; !important phá cascade, hạn chế dùng","rem theo gốc, em theo cha; ưu tiên rem cho nhất quán"],
 "*{box-sizing:border-box}\n.card{padding:16px;margin:8px}\n#main .card p{color:#8b7bff} /* specificity 1-1-1 */",
 [("Selector nào specificity cao nhất?",["#id",".class","thẻ p","*"],0,"Thứ tự: inline style > id > class/attribute/pseudo-class > thẻ. Universal * không tính điểm."),
  ("border-box làm width bao gồm gì?",["Chỉ content","Content + padding + border","Cả margin","Chỉ border"],1,"border-box cộng padding và border vào width khai báo, giúp layout dễ tính; margin luôn nằm ngoài.")],
 [("rem khác em ở đâu?","rem theo font-size gốc (html), em theo font-size phần tử cha."),("Vì sao hạn chế !important?","Nó phá cascade, khó override về sau, gây cuộc chiến specificity.")]),
(0,"DevTools & Debug","Bộ công cụ soi trực tiếp trang đang chạy trong trình duyệt.",
 ["Elements: sửa HTML/CSS nóng để thử nghiệm","Console: log, lỗi đỏ, console.table xem mảng/đối tượng","Network: xem request, status, timing, giả lập mạng chậm","Sources: đặt breakpoint, bước từng dòng, xem call stack"],
 "console.table(users);\n// Sources: click số dòng để đặt breakpoint\ndebugger; // dừng tại đây khi DevTools mở",
 [("Tab nào xem request API và status code?",["Elements","Console","Network","Application"],2,"Network liệt kê mọi request: method, status, thời gian, payload — nơi đầu tiên soi lỗi gọi API."),
  ("debugger; có tác dụng gì?",["Xoá lỗi","Dừng chạy như breakpoint khi DevTools mở","In ra console","Tải lại trang"],1,"Gặp debugger mà DevTools đang mở, JS tạm dừng để soi biến và call stack.")],
 [("Muốn thử sửa CSS nhanh không cần sửa file, dùng tab nào?","Elements — sửa style trực tiếp, thấy ngay kết quả."),("Network throttle dùng để làm gì?","Giả lập mạng chậm/offline để kiểm tra trải nghiệm thực tế.")]),
(0,"Bố cục & Typography","Thiết kế là phân cấp thị giác dẫn mắt người đọc.",
 ["Khoảng trắng tạo nhóm và nhịp; gần nhau = liên quan","Line-height thân bài ~1.5; độ dài dòng lý tưởng 45–75 ký tự","Tương phản chữ/nền ≥ 4.5:1 (WCAG AA) cho chữ thường","Giới hạn 2 font, dùng thang cỡ chữ nhất quán (1.25x)"],
 "h1{font-size:clamp(2rem,5vw,3.5rem)}\np{line-height:1.6;max-width:65ch}\n/* ch = bề rộng ký tự 0 */",
 [("Contrast tối thiểu cho chữ thường theo WCAG AA?",["2:1","3:1","4.5:1","7:1"],2,"AA yêu cầu 4.5:1 cho chữ thường, 3:1 cho chữ lớn; 7:1 là mức AAA."),
  ("Đơn vị ch đo theo gì?",["Chiều cao dòng","Bề rộng ký tự 0 của font","Pixel màn hình","Phần trăm cha"],1,"65ch ≈ 65 ký tự — cách giới hạn độ dài dòng dễ đọc cho đoạn văn.")],
 [("Line-height thân bài nên khoảng bao nhiêu?","Khoảng 1.5–1.6 để chữ thoáng, dễ đọc."),("Vì sao chỉ nên dùng tối đa 2 font?","Giữ nhất quán thị giác, giảm tải font và tránh rối phân cấp.")]),
(1,"Flexbox","Dàn hàng/cột một chiều: phân phối không gian trên một trục.",
 ["justify-content căn theo trục chính, align-items theo trục phụ","flex-direction đổi trục chính (row/column)","gap tạo khoảng cách, không cần margin lẻ","flex: grow shrink basis — phần tử co giãn theo không gian còn lại"],
 ".nav{display:flex;justify-content:space-between;align-items:center;gap:12px}\n.item{flex:1} /* chia đều không gian */",
 [("justify-content căn theo trục nào?",["Trục phụ","Trục chính","Cả hai","Trục z"],1,"justify-content theo trục chính (main axis); align-items theo trục phụ (cross axis)."),
  ("flex:1 nghĩa là gì?",["width 1px","grow:1 shrink:1 basis:0 — chia đều phần dư","Không co giãn","Căn giữa"],1,"flex:1 cho phần tử lớn lên lấp đầy khoảng trống, các item flex:1 chia đều nhau.")],
 [("Đổi trục chính sang chiều dọc dùng gì?","flex-direction: column."),("gap khác margin chỗ nào?","gap chỉ tạo khoảng giữa các item, không có khoảng thừa ở hai đầu.")]),
(1,"CSS Grid","Lưới hai chiều: kiểm soát cả hàng lẫn cột cùng lúc.",
 ["grid-template-columns: repeat(3, 1fr) chia cột đều","fr là đơn vị phần không gian còn lại","minmax + auto-fit: lưới tự responsive không cần media query","grid-template-areas đặt tên vùng, đọc như bản đồ"],
 ".grid{display:grid;gap:16px;\n  grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}",
 [("fr là đơn vị gì?",["Pixel cố định","Phần không gian còn lại (fraction)","Phần trăm cha","Font-size"],1,"1fr nhận một phần không gian trống sau khi trừ khoảng cố định và gap."),
  ("auto-fit + minmax giúp gì?",["Tự thêm/bớt cột theo bề rộng — responsive không cần breakpoint","Tăng tốc độ render","Khoá số cột","Đổi màu lưới"],0,"Cột tự co tối thiểu 240px, thừa chỗ thì thêm cột — lưới thích ứng mọi màn hình.")],
 [("Grid khác Flexbox cốt lõi ở đâu?","Grid hai chiều (hàng + cột), Flexbox một chiều."),("Khi nào dùng grid-template-areas?","Khi muốn đặt tên vùng layout (header/sidebar/main) cho dễ đọc, dễ đổi bố cục.")]),
(1,"Responsive & Fluid","Một giao diện thích ứng mọi màn hình, ưu tiên mobile-first.",
 ["Mobile-first: style gốc cho màn nhỏ, media query nâng cấp lên","clamp(min, ưa thích, max) cho cỡ chữ và khoảng cách co giãn","Container query: component đổi theo bề rộng vùng chứa, không theo viewport","Ảnh responsive: srcset + sizes, loading=lazy"],
 "h1{font-size:clamp(1.6rem,4vw,2.6rem)}\n@media(min-width:768px){.grid{grid-template-columns:1fr 1fr}}\n.card-wrap{container-type:inline-size}",
 [("Mobile-first viết media query theo hướng nào?",["max-width giảm dần","min-width tăng dần","Chỉ dùng height","Không cần query"],1,"Gốc là màn nhỏ; min-width bổ sung style khi màn lớn dần — nhẹ và dễ bảo trì."),
  ("clamp(1rem, 3vw, 2rem) cho kết quả gì?",["Luôn 3vw","Giá trị giữa, kẹt trong [1rem, 2rem]","Luôn 2rem","Lỗi cú pháp"],1,"clamp lấy giá trị ưa thích 3vw nhưng không nhỏ hơn 1rem, không lớn hơn 2rem.")],
 [("Container query khác media query ở điểm nào?","Query theo kích thước vùng chứa component, không theo viewport."),("srcset dùng để làm gì?","Cung cấp nhiều phiên bản ảnh theo độ phân giải/bề rộng để trình duyệt chọn bản phù hợp.")]),
(1,"Transition & Animation","Chuyển động có mục đích: phản hồi, dẫn hướng, tạo cảm giác sống.",
 ["transition cho đổi trạng thái; @keyframes cho chuỗi nhiều bước","Chỉ animate transform & opacity — chạy trên compositor, không reflow","prefers-reduced-motion: tôn trọng người say chuyển động","Duration 150–400ms cho UI; easing tự nhiên như ease-out"],
 ".btn{transition:transform .2s ease-out}\n.btn:hover{transform:translateY(-2px)}\n@media(prefers-reduced-motion:reduce){*{animation:none!important}}",
 [("Cặp thuộc tính nào animate mượt nhất?",["width & height","top & left","transform & opacity","margin & padding"],2,"transform/opacity không kích hoạt layout hay paint, GPU xử lý trực tiếp nên mượt."),
  ("prefers-reduced-motion để làm gì?",["Tăng tốc animation","Phát hiện người dùng muốn giảm chuyển động để tắt/giảm","Đổi màu","Khoá scroll"],1,"Đây là media query tôn trọng cài đặt hệ điều hành của người nhạy cảm chuyển động.")],
 [("transition khác @keyframes thế nào?","transition đổi giữa 2 trạng thái; keyframes định nghĩa chuỗi nhiều bước tự chạy."),("Vì sao animate width dễ giật?","width thay đổi gây reflow layout mỗi khung hình, tốn CPU.")]),
(1,"Kiến trúc CSS","CSS có tổ chức: biến, quy ước đặt tên, lớp cascade rõ ràng.",
 ["Custom properties (--x) kế thừa, đổi runtime → theme/dark mode","BEM: block__element--modifier, tên nói lên quan hệ","@layer kiểm soát thứ tự cascade, layer sau thắng layer trước","color-mix, :has, nesting là CSS hiện đại đã dùng được rộng rãi"],
 ":root{--brand:#6d5cff}\n[data-theme=dark]{--bg:#060614}\n@layer base, components;\n.card__title--hl{color:var(--brand)}",
 [("Custom properties khác biến Sass ở chỗ nào?",["Chạy runtime, kế thừa theo DOM, đổi bằng JS được","Nhanh hơn","Chỉ dùng cho màu","Không kế thừa"],0,"var(--x) sống trong trình duyệt: đổi theme chỉ cần đổi attribute, không build lại."),
  ("BEM .card__title--active: phần --active là gì?",["Block","Element","Modifier","Layer"],2,"block__element--modifier: card là block, title là element, active là biến thể.")],
 [("Đổi dark mode bằng custom properties thế nào?","Gán lại bộ biến dưới selector [data-theme=dark], toàn bộ UI tự đổi."),("@layer giải quyết vấn đề gì?","Kiểm soát thứ tự ưu tiên cascade có chủ đích, tránh cuộc chiến specificity.")]),
(2,"Biến, kiểu & hàm","Nền tảng JS: khai báo đúng, hiểu kiểu, viết hàm sạch.",
 ["let/const phạm vi block; var phạm vi hàm — tránh var","const khoá binding, không khoá object bên trong","Primitive sao chép giá trị; object/array sao chép tham chiếu","Arrow function ngắn gọn và không có this riêng"],
 "const user={name:'Thinh'};\nuser.name='Tom'; // hợp lệ: đổi thuộc tính\n// user={}; // lỗi: đổi binding\nconst add=(a,b)=>a+b;",
 [("const arr=[1,2]; arr.push(3) có hợp lệ?",["Có — const chỉ khoá binding, không khoá nội dung","Không, sẽ lỗi","Chỉ khi dùng let","Tuỳ trình duyệt"],0,"const cấm gán lại biến; object/array bên trong vẫn thay đổi được (muốn khoá dùng Object.freeze)."),
  ("let khác var ở phạm vi nào?",["let theo block {}, var theo hàm","let theo hàm, var theo block","Như nhau","let toàn cục"],0,"let/const bị giới hạn trong block gần nhất; var lọt ra ngoài block, dễ sinh lỗi.")],
 [("Object gán cho biến khác rồi sửa — biến gốc có đổi?","Có, vì cùng tham chiếu tới một object trong bộ nhớ."),("Arrow function khác hàm thường điểm gì lớn?","Không có this/arguments riêng, this lấy theo ngữ cảnh bao quanh.")]),
(2,"DOM & Sự kiện","JS điều khiển trang qua cây DOM và lắng nghe sự kiện.",
 ["querySelector/CSS selector; classList.add/remove/toggle","Event delegation: gắn listener lên cha, dùng e.target.closest","preventDefault chặn hành vi mặc định; stopPropagation chặn nổi bọt","Tạo phần tử: createElement + append; hạn chế innerHTML với dữ liệu người dùng"],
 "list.addEventListener('click',e=>{\n  const btn=e.target.closest('button[data-id]');\n  if(!btn) return;\n  console.log(btn.dataset.id);\n});",
 [("Event delegation là gì?",["Gắn 1 listener trên cha, xử lý cho nhiều con qua e.target","Gắn listener mọi phần tử","Xoá sự kiện","Chặn sự kiện"],0,"Một listener cha bắt sự kiện nổi bọt từ con — nhẹ bộ nhớ, hoạt động cả với phần tử thêm sau."),
  ("preventDefault dùng để làm gì?",["Chặn hành vi mặc định (submit form, mở link)","Chặn nổi bọt","Xoá phần tử","Dừng JS"],0,"Ví dụ e.preventDefault() trong submit để tự xử lý bằng fetch thay vì tải lại trang.")],
 [("Vì sao innerHTML với dữ liệu người dùng nguy hiểm?","Có thể chèn script độc hại → XSS; nên dùng textContent hoặc escape."),("classList.toggle làm gì?","Có class thì gỡ, chưa có thì thêm — tiện cho trạng thái bật/tắt.")]),
(2,"Mảng & Đối tượng","Bộ công cụ xử lý dữ liệu hằng ngày của frontend.",
 ["map biến đổi, filter lọc, reduce gộp — không đột biến mảng gốc","Spread [...] {...} sao chép nông; destructuring rút gọn truy cập","Optional chaining ?. và ?? tránh lỗi undefined/null","find/some/every/includes cho truy vấn nhanh"],
 "const tops=users.filter(u=>u.score>=8)\n  .map(({name,score})=>({name,score}));\nconst city=user?.address?.city ?? 'Chưa rõ';",
 [("map khác forEach ở điểm nào?",["map trả mảng mới, forEach chỉ duyệt","map chậm hơn","forEach trả mảng mới","Như nhau"],0,"map tạo mảng mới cùng độ dài; forEach trả undefined, chỉ để chạy hiệu ứng phụ."),
  ("?? khác || thế nào?",["?? chỉ thay khi null/undefined; || thay mọi giá trị falsy","Như nhau","?? nhanh hơn","|| chỉ cho số"],0,"0 ?? 5 giữ 0; 0 || 5 ra 5 — ?? an toàn cho số 0 và chuỗi rỗng hợp lệ.")],
 [("Spread {...obj} là sao chép sâu hay nông?","Nông — object lồng bên trong vẫn chung tham chiếu."),("reduce dùng khi nào?","Khi gộp mảng thành một giá trị: tổng, nhóm, đếm, dựng object.")]),
(2,"Bất đồng bộ & Fetch","JS một luồng nhưng không chờ đợi: Promise và async/await.",
 ["Promise 3 trạng thái: pending → fulfilled / rejected","async/await là cú pháp dễ đọc trên nền Promise","fetch chỉ reject khi lỗi mạng — 404/500 vẫn resolve, phải check res.ok","try/catch bắt lỗi await; Promise.all chạy song song"],
 "async function load(){\n  try{\n    const res=await fetch('/api/users');\n    if(!res.ok) throw new Error(res.status);\n    return await res.json();\n  }catch(e){ console.error(e); }\n}",
 [("fetch gặp 404 thì sao?",["Reject promise","Resolve bình thường, res.ok=false","Tự retry","Treo máy"],1,"fetch chỉ reject khi lỗi mạng; lỗi HTTP vẫn resolve — luôn kiểm tra res.ok trước khi dùng."),
  ("Promise.all nhận gì và trả gì?",["Mảng promise → promise mảng kết quả, reject nếu một cái fail","Một callback","Chuỗi JSON","Số lượng promise"],0,"Chạy song song, chờ tất cả xong; một promise reject là cả nhóm reject (muốn chịu lỗi dùng allSettled).")],
 [("Vì sao phải check res.ok sau fetch?","Vì status 4xx/5xx không làm fetch reject, dễ tưởng nhầm là thành công."),("await chỉ dùng ở đâu?","Trong hàm async (hoặc top-level của ES module).")]),
(2,"localStorage & JSON","Bộ nhớ trình duyệt: lưu tiến bộ, cài đặt, dữ liệu nhỏ.",
 ["localStorage ~5MB/origin, đồng bộ, chỉ chứa chuỗi — sống mãi","sessionStorage như trên nhưng mất khi đóng tab","JSON.stringify/parse để serialize; undefined & function bị bỏ rơi","Luôn gắn version schema + try/catch khi đọc dữ liệu cũ"],
 "const KEY='app.v1';\nlocalStorage.setItem(KEY,JSON.stringify(state));\nconst state=JSON.parse(localStorage.getItem(KEY)||'{}');",
 [("localStorage lưu được kiểu gì trực tiếp?",["Chuỗi","Object","Mảng","Số"],0,"Chỉ chuỗi — object phải JSON.stringify trước, đọc ra thì JSON.parse."),
  ("sessionStorage khác localStorage khi nào?",["Mất khi đóng tab; localStorage còn mãi","Nhiều dung lượng hơn","Chia sẻ mọi tab","Tự mã hoá"],0,"sessionStorage gắn với tab hiện tại; localStorage bền vững theo origin.")],
 [("Vì sao nên gắn version vào key/schema?","Để nâng cấp cấu trúc dữ liệu về sau không làm hỏng dữ liệu cũ."),("JSON.stringify gặp giá trị undefined trong object thì sao?","Bỏ qua key đó; trong mảng thì biến thành null.")]),
(3,"Scope, Closure & this","Ba khái niệm quyết định việc hiểu JS ở tầng sâu.",
 ["Lexical scope: hàm nhớ nơi nó được viết, không phải nơi được gọi","Closure: hàm giữ quyền truy cập biến của scope cha dù cha đã chạy xong","this của hàm thường theo cách gọi; arrow lấy this ngữ cảnh ngoài","call/apply/bind ép this tường minh"],
 "function counter(){\n  let n=0;\n  return ()=>++n; // closure giữ n\n}\nconst next=counter(); next(); // 1\nnext(); // 2",
 [("Closure là gì?",["Hàm giữ truy cập scope nơi nó sinh ra, kể cả khi scope đó đã chạy xong","Hàm không tham số","Vòng lặp kín","Lỗi bộ nhớ"],0,"Nhờ closure, biến n sống riêng tư trong counter — nền tảng của module pattern và hooks."),
  ("this trong arrow function lấy từ đâu?",["Ngữ cảnh bao quanh lúc định nghĩa","Đối tượng gọi nó","window luôn luôn","Tham số đầu"],0,"Arrow không có this riêng — this theo scope ngoài, không bị đổi bởi cách gọi.")],
 [("Ứng dụng thực tế của closure?","Tạo biến riêng tư: counter, cache, debounce, module pattern."),("bind khác call ở chỗ nào?","bind trả hàm mới gắn this cố định; call gọi ngay với this truyền vào.")]),
(3,"Event Loop","Cách JS một luồng xử lý hàng nghìn việc không đơ.",
 ["Call stack chạy đồng bộ; tác vụ nặng block cả trang","Microtask (Promise.then, queueMicrotask) chạy trước macrotask (setTimeout)","Mỗi vòng: hết stack → vét sạch microtask → một macrotask → render","Hiểu thứ tự này để đoán output và tránh treo UI"],
 "console.log('A');\nsetTimeout(()=>console.log('B'),0);\nPromise.resolve().then(()=>console.log('C'));\nconsole.log('D'); // A D C B",
 [("Thứ tự in của đoạn code mẫu?",["A B C D","A D C B","A D B C","D A C B"],1,"Đồng bộ A, D trước; microtask C chạy trước macrotask B dù timeout=0."),
  ("Tác vụ nào là microtask?",["setTimeout","Promise.then","setInterval","Sự kiện click"],1,"Promise.then và queueMicrotask vào hàng microtask, được vét sạch trước macrotask.")],
 [("Vì sao vòng lặp nặng làm đơ trang?","JS một luồng: chiếm call stack thì render và sự kiện phải chờ."),("Chia việc nặng ra nhiều khung hình bằng cách nào?","setTimeout/requestIdleCallback chia nhỏ, hoặc đẩy sang Web Worker.")]),
(3,"Prototype & Class","Mọi object JS kế thừa qua chuỗi prototype.",
 ["Truy cập thuộc tính không có → dò lên prototype chain","class là cú pháp đẹp trên cơ chế prototype, không phải class kiểu Java","extends + super kế thừa; method nằm trên prototype dùng chung","Ưu tiên composition (ghép chức năng) hơn kế thừa sâu"],
 "class Star{constructor(n){this.n=n}\n  shine(){return this.n+' toả sáng'}}\nclass Nova extends Star{\n  boom(){return super.shine()+' rồi nổ!'}}",
 [("class trong JS bản chất là gì?",["Cú pháp trên cơ chế prototype","Kiểu dữ liệu mới","Chỉ chạy trong TypeScript","Module"],0,"class không đổi cơ chế: method vẫn nằm trên prototype, kế thừa vẫn là prototype chain."),
  ("Thuộc tính không tìm thấy trên object thì sao?",["Dò tiếp lên prototype chain","Trả lỗi ngay","Tạo mới","Trả 0"],0,"JS dò lên chuỗi prototype đến null; hết chuỗi mới trả undefined.")],
 [("Method đặt trong class nằm ở đâu?","Trên prototype — mọi instance dùng chung một hàm."),("Vì sao ưu tiên composition hơn kế thừa sâu?","Ghép chức năng linh hoạt, tránh ràng buộc chặt và chuỗi kế thừa khó sửa.")]),
(3,"Hiệu năng JS","Code nhanh là code làm ít việc và làm đúng lúc.",
 ["Debounce: chờ yên lặng mới chạy (ô tìm kiếm); throttle: tối đa 1 lần/chu kỳ (scroll)","requestAnimationFrame cho animation khớp nhịp màn hình","Lazy load ảnh/module; tránh tạo object trong vòng lặp nóng","Memory leak: listener không gỡ, timer quên clear, tham chiếu toàn cục"],
 "function debounce(fn,ms){let t;\n  return(...a)=>{clearTimeout(t);\n    t=setTimeout(()=>fn(...a),ms)}}\ninput.addEventListener('input',debounce(search,300));",
 [("Ô tìm kiếm gọi API nên dùng gì?",["Debounce — chờ ngừng gõ mới gọi","Throttle — gọi liên tục","Gọi mỗi phím","setInterval"],0,"Debounce 300ms chỉ gọi khi người dùng ngừng gõ, giảm hàng chục request thừa."),
  ("Cuộc scroll cập nhật UI nên dùng gì?",["Throttle hoặc requestAnimationFrame","Debounce 5 giây","Không giới hạn","alert"],0,"Throttle/rAF giới hạn tần suất cập nhật theo nhịp hiển thị, giữ cuộn mượt.")],
 [("Debounce khác throttle một câu?","Debounce chờ yên lặng mới chạy; throttle chạy đều tối đa 1 lần mỗi chu kỳ."),("Ba nguồn memory leak phổ biến?","Listener không gỡ, timer quên clear, tham chiếu toàn cục giữ object lớn.")]),
(3,"TypeScript","JS có kiểu: bắt lỗi lúc viết thay vì lúc chạy.",
 ["Type bị xoá khi chạy — TS chỉ kiểm tra lúc biên dịch","interface/type mô tả hình dạng object; union | cho nhiều khả năng","Generic <T> viết hàm tái sử dụng vẫn an toàn kiểu","Narrowing bằng typeof/in/=== để thu hẹp kiểu trong nhánh"],
 "type User={id:number;name:string};\nfunction first<T>(arr:T[]):T|undefined{\n  return arr[0];\n}\nconst u:User={id:1,name:'Thinh'};",
 [("Type của TS tồn tại lúc runtime không?",["Không — bị xoá khi biên dịch sang JS","Có đầy đủ","Chỉ interface còn","Tuỳ trình duyệt"],0,"TS là lớp kiểm tra tĩnh; chạy thật vẫn là JS thuần, không kiểm tra kiểu lúc runtime."),
  ("Generic <T> giải quyết gì?",["Hàm làm việc nhiều kiểu mà vẫn giữ ràng buộc kiểu","Tăng tốc độ","Tạo biến toàn cục","Ép kiểu"],0,"first<number>([1,2]) trả number — tái sử dụng logic mà không mất an toàn kiểu.")],
 [("Narrowing là gì?","Dùng typeof/===/in để thu hẹp union type trong từng nhánh code."),("interface khác type điểm nào?","interface mở rộng/khai báo trùng được; type linh hoạt hơn với union, intersection, mapped.")]),
(4,"Git & GitHub","Máy thời gian của code: mọi thay đổi có lịch sử và nhánh rẽ.",
 ["commit nhỏ, thông điệp rõ; conventional: feat/fix/docs/refactor","branch tách việc; merge giữ lịch sử, rebase viết lại cho thẳng","PR để review: mô tả what/why, link issue, screenshot nếu đổi UI","Conflict: sửa tay vùng đánh dấu, test lại rồi mới commit"],
 "git checkout -b feat/flashcard\ngit add . && git commit -m 'feat: thêm phiên ôn thẻ'\ngit push -u origin feat/flashcard",
 [("feat: trong commit message nghĩa là gì?",["Thêm tính năng","Sửa lỗi","Xoá code","Đổi tài liệu"],0,"Conventional commits: feat tính năng mới, fix sửa lỗi, docs tài liệu, refactor tái cấu trúc."),
  ("rebase khác merge thế nào?",["Rebase viết lại commit lên nền mới cho lịch sử thẳng; merge giữ nguyên và tạo commit nối","Rebase xoá code","Merge nhanh hơn","Như nhau"],0,"Rebase đẹp lịch sử nhưng đổi hash — không rebase nhánh đã chia sẻ công khai.")],
 [("Vì sao commit nhỏ tốt hơn commit khổng lồ?","Dễ review, dễ revert, dễ tìm nguyên nhân lỗi bằng bisect."),("PR tốt cần những gì?","Mô tả what/why, link issue, cách test, screenshot nếu thay đổi UI.")]),
(4,"npm & Module","Hệ sinh thái gói và cách code JS tách ghép thành module.",
 ["package.json: dependencies (chạy thật) vs devDependencies (công cụ)","Semver MAJOR.MINOR.PATCH: ^1.2.3 cho phép minor, ~1.2.3 chỉ patch","ESM: import/export tĩnh — nền tảng cho tree-shaking","npm scripts chuẩn hoá lệnh: dev, build, test, lint"],
 "{\n  \"scripts\":{\"dev\":\"vite\",\"build\":\"vite build\"},\n  \"dependencies\":{\"zod\":\"^3.23.0\"}\n}",
 [("^1.2.3 cho phép nâng đến đâu?",["<2.0.0 (minor & patch)","Chỉ 1.2.3","<1.3.0","Mọi phiên bản"],0,"^ giữ MAJOR: cho phép 1.x.x mới hơn; ~ chỉ cho phép patch 1.2.x."),
  ("devDependencies khác dependencies khi nào?",["Chỉ cần lúc phát triển/build, không cài ở production","Chạy nhanh hơn","Được mã hoá","Luôn mới hơn"],0,"Tool như ESLint, Vite nằm ở devDependencies; production install có thể bỏ qua.")],
 [("Semver: bản 2.0.0 báo hiệu điều gì?","Thay đổi phá vỡ tương thích (breaking change) so với 1.x."),("ESM là gì?","ES Module: import/export chuẩn của JS, phân tích tĩnh nên bundler tree-shake được.")]),
(4,"Vite & Bundler","Công cụ build hiện đại: dev tức thì, build tối ưu.",
 ["Dev server phục vụ ESM gốc + HMR: sửa là thấy, không reload trang","Build gộp, nén, tree-shaking bỏ code không dùng","Code splitting: tách chunk theo trang/tính năng, tải khi cần","Hash tên file để cache dài hạn an toàn"],
 "npm create vite@latest my-app\ncd my-app && npm i && npm run dev\n# build production:\nnpm run build",
 [("HMR là gì?",["Hot Module Replacement — thay module nóng, giữ trạng thái trang","Tự reload toàn trang","Nén ảnh","Kiểm tra kiểu"],0,"Sửa component thấy ngay kết quả mà không mất state đang có — vòng lặp dev cực nhanh."),
  ("Tree-shaking loại bỏ gì?",["Code không được import/dùng đến","Ảnh nặng","CSS trùng","Dependency cũ"],0,"Nhờ ESM phân tích tĩnh, bundler biết export nào không ai dùng và cắt khỏi bundle.")],
 [("Vì sao file build có hash trong tên?","Nội dung đổi thì tên đổi → cache trình duyệt/CDN dài hạn vẫn an toàn."),("Code splitting lợi gì?","Trang đầu tải ít JS hơn; phần nào dùng mới tải phần đó.")]),
(4,"ESLint & Prettier","Máy gác chất lượng: bắt lỗi logic và thống nhất định dạng.",
 ["ESLint: quy tắc phát hiện lỗi (biến thừa, hook sai chỗ…)","Prettier: chỉ lo format — hết tranh cãi dấu phẩy, xuống dòng","Chạy tự động trước commit (husky + lint-staged) và trong CI","Cấu hình chia sẻ được qua file, cả đội như một"],
 "// eslint.config.js\nexport default [{\n  rules:{'no-unused-vars':'error',\n    'eqeqeq':'error'}\n}];",
 [("Prettier chịu trách nhiệm gì?",["Định dạng code nhất quán","Bắt lỗi lỗi logic","Chạy test","Build"],0,"Prettier chỉ format; bắt lỗi logic/quy tắc là việc của ESLint — hai công cụ bổ trợ nhau."),
  ("eqeqeq ép điều gì?",["Dùng === thay == để tránh ép kiểu ngầm","Đặt tên biến","Xuống dòng","Import"],0,"== tự ép kiểu gây bất ngờ ('1'==1 true); === so sánh cả kiểu, an toàn hơn.")],
 [("Chạy lint tự động trước commit bằng gì?","husky + lint-staged: commit chỉ được tạo khi code đạt chuẩn."),("Vì sao cả đội nên chung cấu hình lint/format?","Code đồng nhất, review tập trung vào logic thay vì tranh cãi hình thức.")]),
(4,"Deploy & CI/CD","Đưa code lên mạng và để máy tự kiểm tra, tự phát hành.",
 ["GitHub Pages: tĩnh miễn phí; Netlify/Vercel: build tự động + serverless","CI: mỗi push chạy lint/test/build — hỏng là biết ngay","Biến môi trường (.env, secrets) không bao giờ commit","Deploy preview mỗi PR; lỗi production thì rollback bản trước"],
 "name: CI\non: push\njobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - run: npm ci && npm run build",
 [("File .env chứa API key có nên commit?",["Không bao giờ — đưa vào secrets của nền tảng CI/host","Có, cho tiện","Chỉ repo private","Tuỳ key"],0,"Key lọt vào lịch sử Git là lộ vĩnh viễn; dùng secrets manager và .gitignore .env."),
  ("GitHub Actions chạy khi nào theo file mẫu?",["Mỗi lần push (on: push)","Mỗi giờ","Chỉ khi release","Thủ công"],0,"on: push kích hoạt workflow mỗi lần đẩy code — lint/test/build tự động.")],
 [("Deploy preview mỗi PR lợi gì?","Review giao diện thật trên URL riêng trước khi gộp vào bản chính."),("Rollback là gì?","Quay về bản phát hành trước ngay lập tức khi bản mới lỗi.")]),
(5,"React cốt lõi","UI = hàm của trạng thái: khai báo giao diện, React lo cập nhật.",
 ["Component nhận props (chỉ đọc), giữ state (đổi được)","setState kích hoạt render lại; cập nhật được gộp (batched)","key ổn định theo id khi render danh sách — index nguy hiểm khi sắp xếp/xoá","JSX là cú pháp; nghĩ theo luồng dữ liệu một chiều"],
 "function Counter(){\n  const [n,setN]=useState(0);\n  return <button onClick={()=>setN(n+1)}>\n    Đã bấm {n} lần</button>;\n}",
 [("Render list nên dùng key gì?",["id ổn định của phần tử","index mảng lúc nào cũng tốt","Math.random()","Tên hiển thị"],0,"key giúp React nhận diện phần tử qua reorder/xoá; index gây lỗi trạng thái lẫn lộn."),
  ("Props trong React có được sửa trực tiếp?",["Không — props chỉ đọc, dữ liệu chảy một chiều từ cha","Có, thoải mái","Chỉ sửa số","Chỉ trong class"],0,"Muốn đổi, cha truyền callback xuống để con yêu cầu cập nhật state của cha.")],
 [("'UI là hàm của state' nghĩa gì?","Khai báo giao diện theo trạng thái hiện tại, React tự đồng bộ DOM khi state đổi."),("Vì sao không gọi setX rồi đọc state mới ngay dòng sau?","Cập nhật state được lên lịch/gộp; giá trị mới có ở lần render kế tiếp.")]),
(5,"Hooks & Effect","Hàm đặc biệt gắn state và hiệu ứng vào function component.",
 ["Chỉ gọi hooks ở top level, không trong if/vòng lặp","useEffect: đồng bộ với thế giới ngoài (fetch, listener, timer)","Cleanup trong effect chạy trước lần effect sau và khi unmount","useMemo/useCallback chỉ dùng khi đo được vấn đề, không rải bừa"],
 "useEffect(()=>{\n  const id=setInterval(tick,1000);\n  return ()=>clearInterval(id); // cleanup\n},[]);",
 [("useEffect với deps [] chạy khi nào?",["Sau mount, cleanup khi unmount","Mỗi render","Không bao giờ","Chỉ khi click"],0,"Deps rỗng = chạy một lần sau lần render đầu; thiếu deps khai báo dễ dính stale closure."),
  ("Vì sao hooks không được gọi trong if?",["React dựa vào thứ tự gọi hooks ổn định giữa các render","Cho code đẹp","If chậm","Trình duyệt cấm"],0,"Thứ tự gọi là cách React khớp hook với state; gọi có điều kiện làm lệch thứ tự → lỗi.")],
 [("Cleanup của useEffect chạy lúc nào?","Trước lần chạy effect kế tiếp và khi component unmount."),("Stale closure trong effect là gì?","Effect giữ giá trị cũ vì thiếu dependency — khai báo đủ deps hoặc dùng functional update.")]),
(5,"Quản lý trạng thái","Đặt state đúng chỗ quan trọng hơn chọn thư viện.",
 ["State cục bộ trước; cần chia sẻ thì lifting state up","Context cho dữ liệu ít đổi (theme, user); value đổi → mọi consumer render","Zustand/Redux cho state client phức tạp, nhiều nơi cùng sửa","Server state (dữ liệu API) giao cho TanStack Query: cache, refetch, loading"],
 "const useStore=create(set=>({\n  count:0,\n  inc:()=>set(s=>({count:s.count+1}))\n}));\n// trong component: const count=useStore(s=>s.count);",
 [("Dữ liệu fetch từ API nên quản bằng gì?",["TanStack Query (server state: cache, refetch, stale)","useEffect + biến toàn cục","localStorage","Redux cho mọi thứ"],0,"Server state có vòng đời riêng (cache, đồng bộ nền); Query chuyên trị, đừng tự chế."),
  ("Lifting state up là gì?",["Đưa state lên cha chung gần nhất để các con cùng chia sẻ","Đưa lên window","Xoá state","Gọi API"],0,"Hai component cần cùng dữ liệu → state đặt ở cha, truyền xuống qua props.")],
 [("Nhược điểm lớn của Context?","Value đổi khiến mọi consumer render lại — không hợp dữ liệu đổi tần suất cao."),("Khi nào cần Zustand/Redux?","State client phức tạp, nhiều màn hình cùng đọc/ghi, cần devtools và quy ước rõ.")]),
(5,"Routing & SPA","Ứng dụng một trang: chuyển màn hình không tải lại trình duyệt.",
 ["Router map URL → component; điều hướng bằng Link, chặn reload","Nested route cho layout lồng nhau (dashboard/…)","Lazy route + Suspense: mỗi trang một chunk, tải khi vào","URL là trạng thái: filter/tab nên nằm trên query string để share được"],
 "const Settings=lazy(()=>import('./Settings'));\n<Route path='/settings' element={\n  <Suspense fallback={<Spinner/>}><Settings/></Suspense>\n}/>",
 [("SPA chuyển trang khác web truyền thống ở đâu?",["Đổi URL và render client-side, không tải lại toàn trang","Nhanh hơn mọi mặt","Không cần server","Không có URL"],0,"Router bắt điều hướng, render component mới; chỉ fetch dữ liệu cần thiết."),
  ("lazy() + Suspense giải quyết gì?",["Tách chunk theo route, trang nào vào mới tải trang đó","Tăng bảo mật","SEO","Cache API"],0,"Bundle ban đầu nhỏ hơn, vào trang con mới tải JS của trang đó.")],
 [("Vì sao filter/tab nên đưa lên URL?","URL share được, back/forward hoạt động đúng, reload giữ trạng thái."),("Nested route dùng khi nào?","Khi các trang chung layout cha (sidebar/header) — Outlet render trang con bên trong.")]),
(5,"Thiết kế component","Component tốt như LEGO: ghép được, thay được, đoán được.",
 ["Composition qua children/slots thay vì hàng chục props boolean","Controlled input: value + onChange — một nguồn sự thật","Tách logic (hooks) khỏi hiển thị (view) để test và tái dùng","Design system: token màu/chữ/khoảng cách + Storybook tài liệu sống"],
 "function Card({title,children,footer}){\n  return <section className='card'>\n    <h3>{title}</h3>{children}{footer}\n  </section>;\n}",
 [("Controlled input là gì?",["value lấy từ state, onChange cập nhật state — React làm chủ giá trị","Input không cần state","Dùng ref đọc value","Input bị khoá"],0,"Một nguồn sự thật: state quyết định hiển thị, dễ validate và đồng bộ."),
  ("Composition hơn props boolean vì sao?",["children/slot ghép linh hoạt, tránh component phình với hàng chục cờ","Nhanh hơn","Ít chữ hơn","Bắt buộc"],0,"<Card footer={<Btn/>}> mở rộng tự nhiên; isX, hasY, showZ… chồng chéo rất khó bảo trì.")],
 [("Storybook dùng để làm gì?","Phát triển & tài liệu hoá component độc lập với từng trạng thái."),("Tách hooks khỏi view lợi gì?","Logic test riêng được, view thuần dễ đọc, tái dùng logic ở nhiều giao diện.")]),
(6,"Node.js & Express","JS phía server: dựng API và dịch vụ bằng cùng một ngôn ngữ.",
 ["Express: app.get/post… map route → handler(req,res)","Middleware chạy theo thứ tự khai báo; next() chuyển tiếp","req.body cần middleware json(); lỗi tập trung ở error handler","Tách route/controller/service để code lớn không rối"],
 "import express from 'express';\nconst app=express();\napp.use(express.json());\napp.get('/api/users',(req,res)=>res.json(users));\napp.listen(3000);",
 [("Middleware trong Express chạy thế nào?",["Theo thứ tự khai báo, gọi next() để đi tiếp","Ngẫu nhiên","Song song","Chỉ một cái"],0,"Thứ tự là tất cả: json() phải trước route đọc body; error handler đặt cuối."),
  ("express.json() làm gì?",["Parse body JSON vào req.body","Trả JSON","Nén response","Kiểm tra kiểu"],0,"Không có nó, req.body của request JSON là undefined — lỗi kinh điển của người mới.")],
 [("res.json khác res.send chỗ nào?","json tự đặt Content-Type application/json và serialize object."),("Vì sao tách route/controller/service?","Mỗi lớp một việc: định tuyến, xử lý request, nghiệp vụ — dễ test và bảo trì.")]),
(6,"Thiết kế REST","API nói chuyện bằng tài nguyên và động từ HTTP chuẩn.",
 ["URL là danh từ số nhiều: /users, /users/42/orders","GET đọc (safe), POST tạo, PUT thay trọn, PATCH sửa phần, DELETE xoá","GET/PUT/DELETE idempotent — gọi lại nhiều lần kết quả như một; POST thì không","Pagination (limit/offset hoặc cursor), versioning /v1, lỗi trả JSON nhất quán"],
 "GET /v1/users?limit=20&offset=40\nPOST /v1/users → 201 + Location\nDELETE /v1/users/42 → 204\n404 {\"error\":\"USER_NOT_FOUND\"}",
 [("Method nào KHÔNG idempotent?",["POST","GET","PUT","DELETE"],0,"POST gọi 3 lần tạo 3 tài nguyên; PUT/DELETE gọi lại cho cùng kết quả cuối."),
  ("Cập nhật một phần tài nguyên dùng method nào?",["PATCH","PUT","GET","HEAD"],0,"PATCH sửa một phần; PUT thay thế toàn bộ tài nguyên bằng bản gửi lên.")],
 [("Tạo tài nguyên thành công trả status nào?","201 Created, kèm header Location trỏ tài nguyên mới."),("Vì sao API cần versioning?","Để đổi breaking change ở /v2 mà client cũ trên /v1 không gãy.")]),
(6,"Xác thực & Phân quyền","Biết người dùng là ai (authn) và được làm gì (authz).",
 ["Session: trạng thái lưu server, cookie giữ id; JWT: token tự chứa, stateless","JWT chỉ ký + base64url, KHÔNG mã hoá — đừng nhét bí mật vào payload","Mật khẩu hash bằng bcrypt/argon2 + salt, không bao giờ lưu thô","Access token ngắn hạn + refresh token xoay vòng; cookie httpOnly chống JS đọc"],
 "const hash=await bcrypt.hash(pw,12);\nconst ok=await bcrypt.compare(pw,hash);\n// cookie: httpOnly, secure, sameSite:'lax'",
 [("JWT payload có được mã hoá không?",["Không — chỉ base64url + chữ ký, ai cũng đọc được","Có, AES mặc định","Tuỳ thư viện","Chỉ phần mật khẩu"],0,"JWT chống giả mạo nhờ chữ ký, không chống đọc — payload đừng chứa dữ liệu nhạy cảm."),
  ("Cookie httpOnly chống gì?",["JS phía client đọc cookie — giảm mất token khi bị XSS","SQL injection","DDoS","CSRF tuyệt đối"],0,"httpOnly khiến document.cookie không thấy token; kết hợp SameSite để giảm CSRF.")],
 [("Session khác JWT cốt lõi ở đâu?","Session lưu trạng thái phía server; JWT tự chứa thông tin, server không cần nhớ."),("Vì sao hash mật khẩu phải kèm salt?","Chống rainbow table và khiến hai mật khẩu giống nhau có hash khác nhau.")]),
(6,"Cơ sở dữ liệu","Nơi dữ liệu sống lâu hơn mọi phiên đăng nhập.",
 ["SQL: bảng, quan hệ, schema chặt, JOIN; NoSQL: document linh hoạt","Index tăng tốc đọc nhưng làm chậm ghi và tốn dung lượng","Transaction ACID: tất cả hoặc không gì — chuyển tiền phải atomic","ORM (Prisma) type-safe + migration; coi chừng truy vấn N+1"],
 "model User{\n  id Int @id @default(autoincrement())\n  email String @unique\n  posts Post[]\n}\n// npx prisma migrate dev",
 [("Index đánh đổi điều gì?",["Đọc nhanh hơn nhưng ghi chậm hơn và tốn thêm dung lượng","Chỉ có lợi","Bảo mật hơn","Nén dữ liệu"],0,"Mỗi lần ghi phải cập nhật mọi index — đánh chỉ mục cột hay truy vấn, đừng đánh bừa."),
  ("N+1 query là lỗi gì?",["Lấy danh sách N phần tử rồi mỗi phần tử một query riêng thay vì 1 query gộp","Tràn số","Sai kiểu","Lỗi mạng"],0,"Khắc phục bằng JOIN/include hoặc batch loader — 1+1 query thay vì 1+N.")],
 [("Transaction ACID bảo đảm gì?","Chuỗi thao tác trọn vẹn hoặc huỷ hết — không có trạng thái lưng chừng."),("SQL và NoSQL chọn thế nào?","Dữ liệu quan hệ chặt, cần JOIN/transaction mạnh → SQL; schema linh hoạt, mở rộng ngang → NoSQL.")]),
(6,"Bảo mật web","Phòng thủ theo lớp: không tin bất kỳ đầu vào nào.",
 ["XSS: chèn script qua dữ liệu — escape output, dùng textContent, bật CSP","SQLi: nối chuỗi query — luôn dùng parameterized query/prepared statement","CSRF: mạo danh request — cookie SameSite + token kiểm tra","CORS là cơ chế trình duyệt, không phải xác thực; helmet đặt security headers; rate limit chống brute-force"],
 "// ĐÚNG: parameterized\ndb.query('SELECT * FROM users WHERE id=$1',[id]);\n// SAI: nối chuỗi\ndb.query('SELECT * FROM users WHERE id='+id);",
 [("Chống SQL injection bằng cách nào?",["Parameterized query — tách dữ liệu khỏi câu lệnh SQL","Escape dấu nháy bằng tay","Đổi mật khẩu DB","Dùng HTTPS"],0,"Tham số hoá khiến input luôn là dữ liệu, không thể trở thành một phần câu lệnh."),
  ("CORS thực chất là gì?",["Cơ chế trình duyệt chặn đọc response cross-origin nếu server không cho phép","Hệ thống đăng nhập","Mã hoá","Tường lửa server"],0,"Server quyết định qua header Access-Control-Allow-*; CORS không thay thế xác thực.")],
 [("XSS phòng thủ chính bằng gì?","Escape/encode output, tránh innerHTML dữ liệu thô, bật Content-Security-Policy."),("CSRF phòng thủ bằng gì?","Cookie SameSite + CSRF token cho hành động đổi trạng thái.")]),
(7,"Kiểm thử","Test là lưới đỡ: sửa code không sợ gãy chỗ khác.",
 ["Kim tự tháp: nhiều unit test, vừa integration, ít e2e","Vitest/Jest: hàm thuần, logic; mock ranh giới (API, thời gian)","Playwright: e2e đa trình duyệt, auto-wait, chụp ảnh hồi quy","Test hành vi người dùng, đừng test chi tiết cài đặt"],
 "import {test,expect} from 'vitest';\ntest('điểm thi',()=>{\n  expect(score(8,10)).toBe(8);\n});\n// e2e: await page.getByRole('button',{name:'Nộp'}).click();",
 [("Kim tự tháp test khuyên gì?",["Nhiều unit, vừa integration, ít e2e","Toàn e2e","Không cần unit","Chỉ test tay"],0,"Unit nhanh và rẻ chạy hàng nghìn cái; e2e chậm và giòn nên dành cho luồng chính."),
  ("Playwright thuộc tầng nào?",["E2E — chạy trình duyệt thật như người dùng","Unit","Lint","Build"],0,"Playwright điều khiển Chromium/Firefox/WebKit, auto-wait phần tử, hợp test luồng hoàn chỉnh.")],
 [("Vì sao test hành vi hơn chi tiết cài đặt?","Refactor nội bộ không làm gãy test; test sống theo giá trị người dùng nhận."),("Mock dùng khi nào?","Cô lập ranh giới chậm/không ổn định: API mạng, thời gian, random.")]),
(7,"Accessibility","Web cho mọi người: bàn phím, screen reader, thị lực kém.",
 ["HTML ngữ nghĩa trước, ARIA chỉ vá khi HTML thiếu","Mọi chức năng dùng được bằng bàn phím; focus nhìn thấy rõ","Contrast AA 4.5:1; không truyền thông tin chỉ bằng màu","Form: label gắn input, lỗi thông báo bằng chữ + aria-live"],
 "<button aria-label='Đóng hộp thoại'>✕</button>\n<label for='email'>Email</label>\n<input id='email' type='email'>",
 [("Nguyên tắc số 1 của ARIA?",["Không dùng ARIA nếu HTML ngữ nghĩa làm được","Càng nhiều càng tốt","Chỉ cho div","Thay thế HTML"],0,"button thật có sẵn focus/keyboard/role; div role=button phải tự làm lại tất cả — dễ thiếu."),
  ("Chỉ dùng màu đỏ/xanh báo đúng sai là sai vì sao?",["Người mù màu không phân biệt — cần thêm icon/chữ","Màu xấu","Tốn băng thông","Không sao cả"],0,"Thông tin phải có kênh thứ hai: ✓/✗, nhãn chữ — màu chỉ là tăng cường.")],
 [("Ba việc a11y cơ bản nhất?","HTML ngữ nghĩa, điều hướng bàn phím đầy đủ, focus hiển thị rõ."),("aria-live dùng khi nào?","Vùng nội dung tự cập nhật (toast, đếm giờ) cần được screen reader đọc lên.")]),
(7,"SEO & Metadata","Để máy tìm hiểu và người share thấy đúng nội dung.",
 ["title + meta description riêng mỗi trang; OG tags cho share mạng xã hội","URL sạch, canonical chống trùng lặp, sitemap.xml khai báo","Nội dung quan trọng nên render server (SSR/SSG) để bot đọc chắc","JSON-LD (schema.org) cho kết quả giàu: sản phẩm, bài viết"],
 "<title>WEB NEBULA — Học web</title>\n<meta name='description' content='…'>\n<meta property='og:image' content='/cover.png'>\n<link rel='canonical' href='https://…'>",
 [("og:image quyết định gì?",["Ảnh hiện khi share link lên mạng xã hội","Ảnh nền trang","Favicon","Ảnh SEO Google Images"],0,"Open Graph tags điều khiển thẻ xem trước trên Facebook/Zalo/Discord khi dán link."),
  ("canonical dùng để làm gì?",["Khai báo URL gốc khi nhiều URL cùng nội dung, gom tín hiệu xếp hạng","Đổi hướng 301","Chặn bot","Tăng tốc"],0,"?utm=… tạo bản trùng; canonical chỉ về bản gốc để không tự cạnh tranh với mình.")],
 [("Vì sao SSR/SSG lợi cho SEO?","HTML có sẵn nội dung cho bot đọc ngay, không phụ thuộc JS chạy."),("JSON-LD là gì?","Dữ liệu có cấu trúc schema.org nhúng trang, giúp máy tìm hiểu và hiện kết quả giàu.")]),
(7,"Hiệu năng web","Tốc độ là tính năng: đo bằng Core Web Vitals, tối ưu có mục tiêu.",
 ["LCP ≤ 2.5s (nội dung lớn nhất), CLS ≤ 0.1 (không nhảy layout), INP ≤ 200ms (phản hồi)","Ảnh: đúng kích thước, AVIF/WebP, srcset, lazy; font-display: swap","Code splitting, preload tài nguyên tới hạn, CDN đưa file tới gần người dùng","Cache bất biến cho file hash; đo bằng Lighthouse + dữ liệu thực"],
 "<img src='hero.avif' width='1200' height='600'\n  loading='lazy' alt='…'>\n<!-- width/height giữ chỗ, CLS không nhảy -->",
 [("CLS đo điều gì?",["Độ ổn định layout — phần tử nhảy bất ngờ","Tốc độ tải","Thời gian phản hồi","Dung lượng"],0,"Ảnh không khai báo kích thước load xong đẩy chữ xuống → CLS xấu; luôn giữ chỗ."),
  ("INP thay FID đo gì?",["Độ trễ tương tác: từ thao tác tới khung hình phản hồi kế tiếp","Tốc độ mạng","Điểm SEO","Bộ nhớ"],0,"INP xét mọi tương tác trong phiên (không chỉ lần đầu), ngưỡng tốt ≤ 200ms.")],
 [("Ba ngưỡng tốt của Core Web Vitals?","LCP ≤ 2.5s, CLS ≤ 0.1, INP ≤ 200ms."),("font-display: swap giải quyết gì?","Hiện chữ bằng font dự phòng ngay, font web tải xong mới thay — không chặn đọc.")]),
(7,"PWA & Biên giới mới","Web vượt khỏi tab: cài được, offline được, tính toán nặng được.",
 ["Service worker chặn fetch, cache thông minh → chạy offline","Manifest: tên, icon, màu → cài lên màn hình như app","Web Worker chạy luồng riêng cho việc nặng (không đụng DOM)","WebAssembly cho tính toán gần native; WebGPU mở đồ hoạ/compute; edge function chạy gần người dùng"],
 "self.addEventListener('fetch',e=>{\n  e.respondWith(caches.match(e.request)\n    .then(r=>r||fetch(e.request)));\n}); // cache-first",
 [("PWA offline được nhờ thành phần nào?",["Service worker chặn fetch và trả từ cache","localStorage","Manifest","HTTPS"],0,"SW đứng giữa trang và mạng: cache-first trả bản lưu khi mất mạng."),
  ("Web Worker khác luồng chính ở đâu?",["Chạy luồng riêng, không truy cập DOM, giao tiếp bằng postMessage","Nhanh gấp đôi mọi việc","Có DOM riêng","Chỉ chạy CSS"],0,"Đẩy việc nặng (parse, tính toán) sang worker để luồng chính rảnh render UI mượt.")],
 [("Manifest PWA cung cấp gì?","Tên, icon, màu, chế độ hiển thị để cài lên màn hình như app native."),("WebAssembly dùng khi nào?","Tác vụ tính toán nặng cần tốc độ gần native: xử lý ảnh, nén, mô phỏng, game.")]),
]

# ============================ SINH DỮ LIỆU MÁY ĐỌC ============================
def build_data():
    levels = [{"id": "L%d" % (i+1), "name": l[0], "slug": l[1], "icon": l[2], "motto": l[3]} for i, l in enumerate(LV)]
    skills, cards, questions = [], [], []
    for si, s in enumerate(SK):
        sid, lid = "S%02d" % (si+1), "L%d" % (s[0]+1)
        skills.append({"id": sid, "level": lid, "name": s[1], "summary": s[2], "points": s[3], "code": s[4]})
        for k, c in enumerate(s[6]):
            cards.append({"id": "C%03d" % (si*2+k+1), "skill": sid, "level": lid, "front": c[0], "back": c[1]})
        for k, q in enumerate(s[5]):
            questions.append({"id": "Q%03d" % (si*2+k+1), "skill": sid, "level": lid,
                              "q": q[0], "options": q[1], "answer": q[2], "explain": q[3]})
    return {"app": "web-nebula", "v": 1, "levels": levels, "skills": skills, "cards": cards, "questions": questions}

# ============================ SINH TÀI LIỆU ============================
def md_levels(data):
    out = {}
    for lv in data["levels"]:
        n = int(lv["id"][1:])
        t = "# Cấp %d — %s %s\n\n> %s\n\n" % (n, lv["icon"], lv["name"], lv["motto"])
        for s in [x for x in data["skills"] if x["level"] == lv["id"]]:
            t += "## %s · %s\n\n%s\n\n**Ý chính**\n\n" % (s["id"], s["name"], s["summary"])
            for p in s["points"]:
                t += "- %s\n" % p
            t += "\n**Code mẫu**\n\n```\n%s\n```\n\n" % s["code"]
            cs = [c for c in data["cards"] if c["skill"] == s["id"]]
            t += "**Flashcard**\n\n"
            for c in cs:
                t += "- `%s` — Hỏi: %s\n  - Đáp: %s\n" % (c["id"], c["front"], c["back"])
            qs = [q for q in data["questions"] if q["skill"] == s["id"]]
            t += "\n**Trắc nghiệm**\n\n"
            for q in qs:
                t += "- `%s` %s\n" % (q["id"], q["q"])
                for i, o in enumerate(q["options"]):
                    t += "  - %s. %s%s\n" % (chr(65+i), o, " ✅" if i == q["answer"] else "")
                t += "  - Giải thích: %s\n" % q["explain"]
            t += "\n"
        out["references/level-%d-%s.md" % (n, lv["slug"])] = t
    return out

def md_curriculum(data):
    t = ("# Lộ trình kỹ năng web — 8 cấp / 40 kỹ năng\n\n"
         "Bộ nhớ kiến thức web của sếp Đoàn Văn Thịnh. Đọc file này để chọn cấp, rồi mở file cấp tương ứng để lấy nội dung đầy đủ.\n\n"
         "**Quy mô:** 8 cấp · 40 kỹ năng · 80 flashcard (`C001`–`C080`) · 80 câu trắc nghiệm (`Q001`–`Q080`).\n\n")
    for lv in data["levels"]:
        ss = [s for s in data["skills"] if s["level"] == lv["id"]]
        t += "## %s · %s %s — %s\n\n" % (lv["id"], lv["icon"], lv["name"], lv["motto"])
        t += "File: `references/level-%s-%s.md`\n\n" % (lv["id"][1:], lv["slug"])
        for s in ss:
            t += "- `%s` **%s** — %s\n" % (s["id"], s["name"], s["summary"])
        t += "\n"
    t += ("## Cách học đề xuất\n\n"
          "- Đi theo cấp tự nhiên; mỗi kỹ năng: đọc 4 ý chính → gõ lại code mẫu → trả lời 2 câu trắc nghiệm → ôn 2 thẻ.\n"
          "- Ôn thẻ bằng lặp lại ngắt quãng: `python3 scripts/srs.py study`.\n"
          "- Sai ở đâu, hệ thống ghi vào khoảng trống: `python3 scripts/srs.py gaps`.\n"
          "- Kiểm tra tổng: `python3 scripts/srs.py exam -n 20 -m 15`.\n")
    return t

def md_flashcards(data):
    t = "# 80 Flashcard — C001 → C080\n\nMỗi thẻ thuộc một kỹ năng. Ôn bằng `scripts/srs.py study`.\n\n"
    for lv in data["levels"]:
        t += "## %s · %s\n\n" % (lv["id"], lv["name"])
        for c in [x for x in data["cards"] if x["level"] == lv["id"]]:
            s = next(x for x in data["skills"] if x["id"] == c["skill"])
            t += "- **%s** (%s · %s)\n  - Hỏi: %s\n  - Đáp: %s\n" % (c["id"], c["skill"], s["name"], c["front"], c["back"])
        t += "\n"
    return t

def md_quiz(data):
    t = "# Ngân hàng 80 câu trắc nghiệm — Q001 → Q080\n\nĐáp án đúng đánh ✅. Luôn kèm giải thích khi chấm.\n\n"
    for lv in data["levels"]:
        t += "## %s · %s\n\n" % (lv["id"], lv["name"])
        for q in [x for x in data["questions"] if x["level"] == lv["id"]]:
            s = next(x for x in data["skills"] if x["id"] == q["skill"])
            t += "### %s — %s (%s)\n\n%s\n\n" % (q["id"], s["name"], q["skill"], q["q"])
            for i, o in enumerate(q["options"]):
                t += "- %s. %s%s\n" % (chr(65+i), o, " ✅" if i == q["answer"] else "")
            t += "\n**Giải thích:** %s\n\n" % q["explain"]
    return t

PROTOCOL = """# Giao thức ôn tập & chấm điểm

## Lặp lại ngắt quãng (Leitner 6 hộp)

- Hộp và khoảng ôn: hộp 0 = 10 phút, hộp 1 = 1 ngày, hộp 2 = 3 ngày, hộp 3 = 7 ngày, hộp 4 = 21 ngày, hộp 5 = 60 ngày.
- Đánh giá sau khi lật thẻ:
  - `0 Quên` → về hộp 0, hẹn 10 phút, ghi 1 lần quên (lapse) vào kỹ năng.
  - `1 Khó` → giữ hộp, hẹn lại tối thiểu 1 ngày.
  - `2 Được` → lên 1 hộp, hẹn theo hộp mới.
  - `3 Dễ` → lên 2 hộp, hẹn bằng 1.3 lần khoảng của hộp mới.
- Thẻ được coi là **thuộc** khi ở hộp ≥ 4.
- Mỗi phiên: thẻ đến hạn trước (xếp theo hạn tăng dần), rồi tới thẻ mới, giới hạn mặc định 10 thẻ mới/ngày.

## Khoảng trống kiến thức

- Điểm nguy hiểm của kỹ năng = `số câu sai × 2 + số lần quên thẻ`.
- Kỹ năng có điểm > 0 được liệt kê, xếp giảm dần; đánh dấu đã xử lý sẽ ẩn tới khi có lỗi mới hơn.
- Vá khoảng trống: ôn lại đúng 2 thẻ của kỹ năng đó, rồi làm lại 2 câu trắc nghiệm của nó.

## Thi thử

- Trộn ngẫu nhiên từ toàn bộ 80 câu; số câu 10/20/40, thời gian 5–45 phút.
- Điểm thang 10 = `số câu đúng / tổng câu × 10`, làm tròn 1 chữ số.
- Xếp loại: ≥9 xuất sắc · ≥8 vững vàng · ≥6.5 khá · ≥5 cần ôn · <5 quay lại nền tảng.
- Hết giờ tự nộp; câu bỏ trống tính sai.

## Tiến bộ

- XP: +2 mỗi thẻ ôn, +5 mỗi câu trắc nghiệm đúng, +3 mỗi câu thi đúng, +20 thưởng khi điểm thi ≥ 8.
- Chuỗi ngày (streak) tăng khi học liên tiếp hai ngày liền nhau.
- Cấp danh xưng theo XP: 0 Tân tinh · 200 Sao lùn · 600 Sao chính · 1500 Sao khổng lồ · 3000 Siêu tân tinh · 6000 Hố đen tri thức.

## Quy tắc trình bày khi dạy sếp

- Tiếng Việt, gọi người học là **sếp**, ngắn gọn, gạch đầu dòng, không dùng bảng.
- Công thức Toán–Lý–Hóa viết bằng LaTeX.
- Dán nhãn `FACT` / `INFERENCE` / `ASSUMPTION`; điều chưa kiểm chứng ghi `CHƯA ĐO`, chưa xác định ghi `CHƯA XÁC ĐỊNH`.
- Không bịa số liệu, không bịa nguồn; dữ kiện nhạy thời gian (phiên bản thư viện, API mới) phải tra cứu trước rồi mới khẳng định.
"""

SKILL_MD = """---
name: web-nebula
description: Bộ nhớ kỹ năng web 8 cấp / 40 kỹ năng (HTML, CSS, Flexbox, Grid, JavaScript, bất đồng bộ, event loop, TypeScript, Git, npm, Vite, ESLint, CI/CD, React, hooks, state, routing, Node/Express, REST, JWT, database, bảo mật OWASP, testing, accessibility, SEO, Core Web Vitals, PWA) kèm 80 flashcard lặp lại ngắt quãng, 80 câu trắc nghiệm có giải thích và CLI srs.py để ôn thẻ, ra đề, thi thử, soi khoảng trống kiến thức. Dùng khi sếp học hoặc luyện web, hỏi khái niệm web, muốn ôn tập/kiểm tra, cần review code web theo chuẩn, hoặc cần dựng web học tập một file chạy offline.
---

# WEB NEBULA — skill kỹ năng web của sếp Đoàn Văn Thịnh

## Cách làm việc bắt buộc

- Trả lời **tiếng Việt**, gọi người dùng là **sếp**, xưng em/Tom; ngắn gọn, gạch đầu dòng, **không dùng bảng**.
- Công thức Toán–Lý–Hóa viết bằng LaTeX; code để trong khối code.
- Dán nhãn `FACT` / `INFERENCE` / `ASSUMPTION`; chưa kiểm chứng ghi `CHƯA ĐO`, chưa rõ ghi `CHƯA XÁC ĐỊNH`. Không bịa số liệu, không bịa nguồn.
- Dữ kiện nhạy thời gian (phiên bản thư viện, API mới, ngưỡng chuẩn): tra cứu trước khi khẳng định; ưu tiên nguồn bậc 1–2, không dùng bách khoa mở.
- Không tự ghi vào kho hồ sơ của sếp khi chưa được duyệt; đề xuất nội dung rồi chờ đồng ý.

## Bản đồ file

- `references/curriculum.md` — lộ trình 8 cấp, danh mục 40 kỹ năng, chọn file cần đọc.
- `references/level-1-nen-tang.md` … `references/level-8-van-hanh.md` — nội dung đầy đủ từng cấp: 4 ý chính, code mẫu, flashcard, trắc nghiệm kèm giải thích.
- `references/flashcards.md` — 80 thẻ `C001`–`C080`.
- `references/quiz-bank.md` — 80 câu `Q001`–`Q080` kèm đáp án và giải thích.
- `references/protocol.md` — thuật toán Leitner, cách tính khoảng trống, thang điểm thi, XP, quy tắc trình bày.
- `scripts/data.json` — dữ liệu máy đọc (levels, skills, cards, questions).
- `scripts/srs.py` — CLI ôn tập, trắc nghiệm, thi thử, khoảng trống, xuất/nhập.
- `scripts/validate.py` — kiểm định tính toàn vẹn gói skill.

**Nguyên tắc nạp:** đọc `references/curriculum.md` trước, chỉ mở file cấp liên quan tới câu hỏi. Đừng nạp cả 8 cấp vào ngữ cảnh.

## Quy trình

**1. Dạy / giải thích một khái niệm web**
Xác định kỹ năng → mở file cấp tương ứng → trả lời theo 4 ý chính + code mẫu, tối đa ~150 từ trừ khi sếp hỏi sâu → chốt bằng 1 câu trắc nghiệm của chính kỹ năng đó để kiểm tra hiểu.

**2. Ôn thẻ (lặp lại ngắt quãng)**
Chạy `python3 scripts/srs.py study` (hoặc `--level N`, `--skill S12`, `--random 10`). Nếu không chạy được script, đọc `references/flashcards.md`, chọn thẻ đến hạn theo `state.json`, hỏi–đáp thủ công rồi ghi lại đánh giá theo `references/protocol.md`.

**3. Ra đề / chấm trắc nghiệm**
Lấy câu từ `references/quiz-bank.md` theo cấp hoặc kỹ năng. Khi chấm: nêu đúng/sai, đáp án đúng, **luôn kèm giải thích**. Ghi câu sai vào khoảng trống.

**4. Thi thử**
`python3 scripts/srs.py exam -n 20 -m 15`. Trả về điểm thang 10, xếp loại, và danh sách câu sai kèm giải thích. Đề xuất ôn đúng các kỹ năng sai.

**5. Vá khoảng trống**
`python3 scripts/srs.py gaps` → lấy kỹ năng nguy hiểm nhất → ôn 2 thẻ + làm 2 câu của kỹ năng đó → đánh dấu xử lý bằng `gaps --resolve S12`.

**6. Review code web**
Soi theo thứ tự: ngữ nghĩa HTML & a11y (Cấp 1, 8) → layout/CSS hiện đại (Cấp 2) → logic JS & bất đồng bộ (Cấp 3, 4) → kiến trúc component/state (Cấp 6) → bảo mật & API (Cấp 7) → hiệu năng/SEO/test (Cấp 8). Mỗi lỗi: chỉ rõ dòng, giải thích vì sao sai, đưa bản sửa tối thiểu.

**7. Dựng web học tập cho sếp**
Mặc định: **một file HTML/CSS/JS thuần**, mở trình duyệt là chạy, offline được, phong cách galaxy/vũ trụ. Bắt buộc có: flashcard lặp lại ngắt quãng, trắc nghiệm chấm kèm giải thích, thi thử bấm giờ, mục khoảng trống kiến thức, tiến bộ lưu `localStorage` + xuất/nhập JSON. Không phụ thuộc CDN cho chức năng cốt lõi.

## Lệnh hay dùng

```bash
python3 scripts/srs.py stats                 # tiến bộ tổng
python3 scripts/srs.py due --level 3         # thẻ đến hạn cấp 3
python3 scripts/srs.py study --new 10        # phiên ôn
python3 scripts/srs.py quiz --level 7 -n 6   # luyện 6 câu backend
python3 scripts/srs.py exam -n 20 -m 15      # thi thử
python3 scripts/srs.py gaps                  # khoảng trống
python3 scripts/srs.py export --md-file web-skills.md --json-file tien-bo.json
python3 scripts/validate.py                  # kiểm định gói
```

## Đồng bộ với app WEB NEBULA

App một file `web-nebula.html` dùng chung thang đánh giá và schema tiến bộ. Nhập tiến bộ từ app:
`python3 scripts/srs.py import --file web-nebula-tien-bo-YYYY-MM-DD.json`.
Xuất kiến thức cho kho hồ sơ: `export --md-file web-skills.md` rồi sếp tự upload lên `LyFp-1/Tu-hoc`.

## Ranh giới

- Skill này là kiến thức nền ổn định, **không** thay thế tra cứu phiên bản/API mới.
- Không tự sửa kho hồ sơ, không tự commit, không lan truyền nội dung hồ sơ cá nhân của sếp.
"""

README_MD = """# web-nebula — Agent Skill kỹ năng web

Gói kiến thức web 8 cấp / 40 kỹ năng + 80 flashcard + 80 câu trắc nghiệm + CLI ôn tập. Chạy hoàn toàn offline, chỉ cần Python 3.8+ (thư viện chuẩn).

## Cài cho Claude Code

```bash
mkdir -p .claude/skills
cp -r web-nebula .claude/skills/
```

Hoặc cấp người dùng: `~/.claude/skills/web-nebula/`. Claude tự nạp `SKILL.md` khi câu hỏi chạm tới chủ đề web.

## Cài cho Claude.ai / ChatGPT / Gemini

- Claude.ai: tải `web-nebula-skill.zip` lên phần Skills của Project.
- ChatGPT/Gemini web: dán `SKILL.md` + `references/curriculum.md` vào đầu phiên, kèm file cấp cần học.
- Gemini CLI / agent đọc `AGENTS.md`: trỏ thẳng tới thư mục này trong `AGENTS.md`.

## Dùng CLI

```bash
cd web-nebula
python3 scripts/srs.py stats
python3 scripts/srs.py study --level 2 --new 10
python3 scripts/srs.py quiz --skill S27
python3 scripts/srs.py exam -n 20 -m 15
python3 scripts/srs.py gaps
python3 scripts/srs.py export --md-file web-skills.md
python3 scripts/validate.py
```

Tiến bộ lưu ở `scripts/state.json` (đổi chỗ bằng `--state /duong/dan/state.json`).

## Kiểm định

`python3 scripts/validate.py` kiểm tra: đủ 8 cấp / 40 kỹ năng / 80 thẻ / 80 câu, id duy nhất, đáp án hợp lệ, frontmatter đúng chuẩn, file tham chiếu tồn tại, script biên dịch được. In ĐẠT / KHÔNG ĐẠT và trả mã thoát tương ứng.

## Nội dung

- Cấp 1 Nền tảng web · Cấp 2 CSS hiện đại · Cấp 3 JS cốt lõi · Cấp 4 JS nâng cao
- Cấp 5 Công cụ & quy trình · Cấp 6 Framework & kiến trúc · Cấp 7 Backend & API · Cấp 8 Chất lượng & vận hành

Biên soạn cho sếp Đoàn Văn Thịnh. Nội dung hồ sơ cá nhân: không lan truyền.
"""

# ============================ CLI SRS (sinh ra file) ============================
SRS_SRC = r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WEB NEBULA SRS — ôn thẻ, trắc nghiệm, thi thử, khoảng trống kiến thức."""
import argparse, json, random, sys, time
from datetime import datetime, date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
LEVELS, SKILLS, CARDS, QUESTIONS = DATA["levels"], DATA["skills"], DATA["cards"], DATA["questions"]
SK_BY_ID = {s["id"]: s for s in SKILLS}
CARDS_BY_SKILL = {}
for c in CARDS:
    CARDS_BY_SKILL.setdefault(c["skill"], []).append(c)
DAY = 86400
INTD = [10/1440, 1, 3, 7, 21, 60]
BLANK = {"v": 1, "xp": 0, "streak": 0, "lastDay": None, "cards": {}, "sk": {}, "gapsOff": {}, "exams": []}


def fresh():
    return json.loads(json.dumps(BLANK))


def load(p):
    if p.exists():
        try:
            st = fresh()
            st.update(json.loads(p.read_text(encoding="utf-8")))
            return st
        except Exception:
            print("⚠️  State hỏng — dùng state mới.")
    return fresh()


def save(p, st):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def card(st, cid):
    return st["cards"].setdefault(cid, {"b": 0, "due": 0, "reps": 0, "lapse": 0, "seen": False})


def skst(st, sid):
    return st["sk"].setdefault(sid, {"c": 0, "w": 0, "lw": 0})


def next_due(c, r, now):
    b = c["b"]
    if r == 0:
        return 0, now + 600
    if r == 1:
        return b, now + max(1, INTD[b]) * DAY
    if r == 2:
        b = min(5, b + 1)
        return b, now + INTD[b] * DAY
    b = min(5, b + 2)
    return b, now + round(INTD[b] * 1.3 * DAY)


def fmt_due(sec):
    if sec < 3600:
        return "%d phút" % max(1, round(sec / 60))
    if sec < DAY:
        return "%d giờ" % round(sec / 3600)
    return "%d ngày" % round(sec / DAY)


def rate(st, cid, r):
    now = time.time()
    c = card(st, cid)
    b, due = next_due(c, r, now)
    c.update({"b": b, "due": due, "seen": True, "reps": c["reps"] + 1})
    if r == 0:
        c["lapse"] += 1
        skst(st, next(x for x in CARDS if x["id"] == cid)["skill"])["lw"] = now


def touch_day(st):
    t = date.today().isoformat()
    if st["lastDay"] == t:
        return
    y = (date.today() - timedelta(days=1)).isoformat()
    st["streak"] = st["streak"] + 1 if st["lastDay"] == y else 1
    st["lastDay"] = t


def rank(xp):
    for lim, name in [(6000, "Hố đen tri thức"), (3000, "Siêu tân tinh"), (1500, "Sao khổng lồ"),
                      (600, "Sao chính"), (200, "Sao lùn")]:
        if xp >= lim:
            return name
    return "Tân tinh"


def mastery(st, sid):
    cs = [card(st, c["id"]) for c in CARDS_BY_SKILL[sid]]
    s = skst(st, sid)
    if not any(c["seen"] for c in cs) and s["c"] + s["w"] == 0:
        return 0
    box = sum(c["b"] if c["seen"] else 0 for c in cs) / (5 * len(cs))
    acc = s["c"] / (s["c"] + s["w"]) if s["c"] + s["w"] else 0
    return round(box * 60 + acc * 40)


def due_cards(st, level=None):
    now = time.time()
    out = [c for c in CARDS if (level is None or c["level"] == level)
           and st["cards"].get(c["id"], {}).get("seen") and st["cards"][c["id"]]["due"] <= now]
    return sorted(out, key=lambda c: st["cards"][c["id"]]["due"])


def new_cards(st, level=None):
    return [c for c in CARDS if (level is None or c["level"] == level)
            and not st["cards"].get(c["id"], {}).get("seen")]


def gaps(st):
    out = []
    for s in SKILLS:
        x = skst(st, s["id"])
        lapse = sum(card(st, c["id"])["lapse"] for c in CARDS_BY_SKILL[s["id"]])
        sev = x["w"] * 2 + lapse
        if sev > 0 and st["gapsOff"].get(s["id"], 0) < x["lw"]:
            out.append({"skill": s["id"], "name": s["name"], "wrong": x["w"], "lapse": lapse, "severity": sev})
    return sorted(out, key=lambda g: -g["severity"])


def lvarg(n):
    return None if n is None or n < 1 else "L%d" % n


def ask(prompt):
    return input(prompt).strip()


def pick_letter(txt, k=4):
    t = txt.strip().upper()
    if t in [chr(65 + i) for i in range(k)]:
        return ord(t) - 65
    if t.isdigit() and 1 <= int(t) <= k:
        return int(t) - 1
    return None


# ---------------- commands ----------------
def cmd_stats(st, a):
    c = sum(x["c"] for x in st["sk"].values())
    w = sum(x["w"] for x in st["sk"].values())
    mastered = sum(1 for x in CARDS if st["cards"].get(x["id"], {}).get("b", 0) >= 4 and st["cards"][x["id"]]["seen"])
    done = sum(1 for s in SKILLS if mastery(st, s["id"]) >= 80)
    d = {"xp": st["xp"], "rank": rank(st["xp"]), "streak": st["streak"], "due": len(due_cards(st)),
         "new": len(new_cards(st)), "mastered_cards": mastered, "total_cards": len(CARDS),
         "accuracy": round(c / (c + w) * 100) if c + w else 0, "skills_mastered": done,
         "total_skills": len(SKILLS), "exams": len(st["exams"]), "gaps": len(gaps(st))}
    if a.json:
        print(json.dumps(d, ensure_ascii=False, indent=1)); return
    print("✦ %d XP — %s · chuỗi %d ngày" % (d["xp"], d["rank"], d["streak"]))
    print("Thẻ đến hạn: %d · thẻ mới: %d · đã thuộc: %d/%d" % (d["due"], d["new"], d["mastered_cards"], d["total_cards"]))
    print("Trắc nghiệm đúng: %d%% · kỹ năng thành thạo: %d/%d" % (d["accuracy"], d["skills_mastered"], d["total_skills"]))
    print("Lượt thi đã lưu: %d · khoảng trống: %d" % (d["exams"], d["gaps"]))


def cmd_due(st, a):
    lv = lvarg(a.level)
    d, n = due_cards(st, lv), new_cards(st, lv)
    if a.json:
        print(json.dumps({"due": d, "new_available": len(n)}, ensure_ascii=False, indent=1)); return
    print("Đến hạn: %d · mới: %d" % (len(d), len(n)))
    for c in d[:a.limit]:
        print("  %s [%s] %s" % (c["id"], c["skill"], c["front"]))


def cmd_study(st, a, p):
    lv = lvarg(a.level)
    if a.skill:
        queue = [c["id"] for c in CARDS_BY_SKILL[a.skill]]
        random.shuffle(queue)
    elif a.random:
        queue = [c["id"] for c in CARDS]; random.shuffle(queue); queue = queue[:a.random]
    else:
        queue = [c["id"] for c in due_cards(st, lv)]
        nc = new_cards(st, lv)
        if a.shuffle:
            random.shuffle(nc)
        queue += [c["id"] for c in nc[:a.new]]
    if not queue:
        print("🌙 Không còn thẻ đến hạn. Thử --random 10 hoặc đổi --level."); return
    by_id = {c["id"]: c for c in CARDS}
    ok = 0
    print("Phiên %d thẻ. Enter để lật, rồi chấm 0 Quên / 1 Khó / 2 Được / 3 Dễ. Gõ q để dừng.\n" % len(queue))
    for i, cid in enumerate(queue, 1):
        c = by_id[cid]
        print("[%d/%d] %s · %s" % (i, len(queue), cid, SK_BY_ID[c["skill"]]["name"]))
        print("  Hỏi: %s" % c["front"])
        if ask("  (Enter để lật) ").lower() == "q":
            break
        print("  Đáp: %s" % c["back"])
        previews = " · ".join("%d=%s" % (r, fmt_due(next_due(card(st, cid), r, time.time())[1] - time.time())) for r in range(4))
        print("  Hẹn: %s" % previews)
        while True:
            t = ask("  Chấm 0-3: ")
            if t.lower() == "q":
                save(p, st); print("Đã lưu phiên."); return
            if t in "0123" and len(t) == 1:
                r = int(t); break
            print("  Nhập 0, 1, 2 hoặc 3.")
        rate(st, cid, r)
        if r >= 2:
            ok += 1
        st["xp"] += 2
        save(p, st)
        print()
    touch_day(st); save(p, st)
    print("✨ Xong: %d/%d thẻ nhớ chắc. Tổng %d XP." % (ok, len(queue), st["xp"]))


def cmd_quiz(st, a, p):
    pool = [q for q in QUESTIONS if (a.skill is None or q["skill"] == a.skill)
            and (lvarg(a.level) is None or q["level"] == lvarg(a.level))]
    if not pool:
        print("Không có câu hỏi khớp bộ lọc."); return
    random.shuffle(pool)
    pool = pool[:a.n]
    ok, weak = 0, []
    for i, q in enumerate(pool, 1):
        order = list(range(4)); random.shuffle(order)
        print("\n[%d/%d] %s · %s" % (i, len(pool), q["id"], SK_BY_ID[q["skill"]]["name"]))
        print("  %s" % q["q"])
        for k, oi in enumerate(order):
            print("  %s. %s" % (chr(65 + k), q["options"][oi]))
        while True:
            t = ask("  Chọn A-D (hoặc 1-4): ")
            pick = pick_letter(t)
            if pick is not None:
                break
            print("  Nhập A, B, C, D hoặc 1-4.")
        chosen = order[pick]
        good = chosen == q["answer"]
        s = skst(st, q["skill"])
        if good:
            ok += 1; s["c"] += 1; st["xp"] += 5
            print("  ✓ Chính xác!")
        else:
            s["w"] += 1; s["lw"] = time.time(); weak.append(q["skill"])
            print("  ✗ Chưa đúng. Đáp án: %s. %s" % (chr(65 + order.index(q["answer"])), q["options"][q["answer"]]))
        print("  Giải thích: %s" % q["explain"])
        save(p, st)
    touch_day(st); save(p, st)
    print("\n🎯 Kết quả: %d/%d câu đúng." % (ok, len(pool)))
    if weak:
        print("Kỹ năng cần ôn: %s" % ", ".join(sorted(set(weak))))
        print("Vá ngay: python3 scripts/srs.py study --skill %s" % sorted(set(weak))[0])


def cmd_exam(st, a, p):
    pool = QUESTIONS[:]; random.shuffle(pool); pool = pool[:min(a.n, len(pool))]
    total = a.m * 60
    end = time.time() + total
    ans = [None] * len(pool)
    orders = []
    for q in pool:
        o = list(range(4)); random.shuffle(o); orders.append(o)
    print("🛰 Thi thử %d câu / %d phút. Trả lời A-D, 'b' bỏ qua, 's' nộp sớm.\n" % (len(pool), a.m))

    def remaining():
        return max(0, end - time.time())

    def show(i):
        q, o = pool[i], orders[i]
        mm, ss = divmod(int(remaining()), 60)
        print("\n[Câu %d/%d · còn %02d:%02d] %s" % (i + 1, len(pool), mm, ss, q["q"]))
        for k, oi in enumerate(o):
            print("  %s. %s" % (chr(65 + k), q["options"][oi]))

    expired = False
    stop = False
    for rnd in (0, 1):
        if rnd == 1 and not any(x is None for x in ans):
            break
        if rnd == 1:
            print("\n— Vòng vét câu bỏ trống —")
        for i in range(len(pool)):
            if ans[i] is not None:
                continue
            if remaining() <= 0:
                expired = True; break
            show(i)
            t = ask("  > ").lower()
            if t == "s":
                stop = True; break
            if t == "b":
                continue
            pick = pick_letter(t)
            if pick is not None:
                ans[i] = orders[i][pick]
        if expired or stop:
            break
    ok = 0
    print("\n===== KẾT QUẢ =====")
    for i, q in enumerate(pool):
        good = ans[i] == q["answer"]
        s = skst(st, q["skill"])
        if good:
            ok += 1; s["c"] += 1
        else:
            s["w"] += 1; s["lw"] = time.time()
            print("✗ Câu %d (%s): bạn chọn %s · đúng %s. %s" % (
                i + 1, q["id"],
                q["options"][ans[i]] if ans[i] is not None else "(bỏ trống)",
                q["options"][q["answer"]], q["explain"]))
    score = ok / len(pool) * 10
    band = ("🌟 Siêu tân tinh — xuất sắc" if score >= 9 else "💫 Sao khổng lồ — vững vàng" if score >= 8
            else "⭐ Sao chính — khá tốt" if score >= 6.5 else "🌫 Tinh vân đang tụ — cần ôn" if score >= 5
            else "🪨 Bụi sao — quay lại nền tảng")
    st["exams"].insert(0, {"d": int(time.time()), "s": round(score, 1), "ok": ok, "n": len(pool), "min": a.m})
    st["exams"] = st["exams"][:6]
    st["xp"] += ok * 3 + (20 if score >= 8 else 0)
    touch_day(st); save(p, st)
    print("\n%s  %d/%d câu đúng · %.1f điểm%s" % (band, ok, len(pool), score, " · hết giờ, tự nộp" if expired else ""))
    print("Soi khoảng trống: python3 scripts/srs.py gaps")


def cmd_gaps(st, a, p):
    if a.resolve:
        st["gapsOff"][a.resolve] = time.time(); save(p, st)
        print("Đã đánh dấu xử lý %s." % a.resolve); return
    g = gaps(st)
    if a.json:
        print(json.dumps(g, ensure_ascii=False, indent=1)); return
    if not g:
        print("✨ Chưa phát hiện khoảng trống."); return
    for x in g:
        print("⚠ %s %s — sai %d câu, quên %d thẻ, nguy hiểm %d" % (x["skill"], x["name"], x["wrong"], x["lapse"], x["severity"]))
    print("\nVá ngay: python3 scripts/srs.py study --skill %s" % g[0]["skill"])


def cmd_export(st, a, p):
    if a.json_file:
        Path(a.json_file).write_text(json.dumps({"app": "web-nebula", "v": 1,
            "at": datetime.now().isoformat(timespec="seconds"), "st": st}, ensure_ascii=False, indent=1), encoding="utf-8")
        print("Đã xuất tiến bộ → %s" % a.json_file)
    if a.md_file:
        t = "# Web Skills — Cơ bản → Nâng cao\n\n> Bộ nhớ kỹ năng web của sếp Đoàn Văn Thịnh, xuất ngày %s.\n\n" % date.today().strftime("%d/%m/%Y")
        for lv in LEVELS:
            t += "## %s — %s (%s)\n\n" % (lv["id"], lv["name"], lv["motto"])
            for s in [x for x in SKILLS if x["level"] == lv["id"]]:
                t += "### %s\n\n%s\n\n" % (s["name"], s["summary"])
                for pt in s["points"]:
                    t += "- %s\n" % pt
                t += "\n```\n%s\n```\n\n**Flashcards:**\n" % s["code"]
                for c in CARDS_BY_SKILL[s["id"]]:
                    t += "- Hỏi: %s → Đáp: %s\n" % (c["front"], c["back"])
                t += "\n**Trắc nghiệm:**\n"
                for q in [x for x in QUESTIONS if x["skill"] == s["id"]]:
                    t += "- %s\n" % q["q"]
                    for i, o in enumerate(q["options"]):
                        t += "  - %s. %s%s\n" % (chr(65 + i), o, " ✅" if i == q["answer"] else "")
                    t += "  - Giải thích: %s\n" % q["explain"]
                t += "\n"
        Path(a.md_file).write_text(t, encoding="utf-8")
        print("Đã xuất kiến thức → %s (upload lên kho Tu-hoc)" % a.md_file)
    if not a.json_file and not a.md_file:
        print("Chọn --md-file và/hoặc --json-file.")


def cmd_import(st, a, p):
    raw = json.loads(Path(a.file).read_text(encoding="utf-8"))
    incoming = raw.get("st") if raw.get("app") == "web-nebula" else raw
    if not isinstance(incoming, dict) or incoming.get("v") != 1:
        print("File không hợp lệ — cần tiến bộ xuất từ WEB NEBULA (v=1)."); sys.exit(1)
    if p.exists():
        p.with_suffix(".bak.json").write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    new = fresh(); new.update(incoming)
    save(p, new)
    print("Đã nhập tiến bộ. Bản cũ lưu ở %s" % p.with_suffix(".bak.json").name)


def cmd_reset(st, a, p):
    if not a.yes and ask("Xoá toàn bộ tiến bộ? gõ 'co' để xác nhận: ").lower() != "co":
        print("Đã huỷ."); return
    if p.exists():
        p.with_suffix(".bak.json").write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    save(p, fresh())
    print("Đã đặt lại. Bản cũ lưu ở %s" % p.with_suffix(".bak.json").name)


def main():
    ap = argparse.ArgumentParser(description="WEB NEBULA — ôn tập kỹ năng web")
    ap.add_argument("--state", help="đường dẫn file state.json")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("stats", help="xem tiến bộ"); s.add_argument("--json", action="store_true")
    d = sub.add_parser("due", help="thẻ đến hạn")
    d.add_argument("--level", type=int); d.add_argument("--limit", type=int, default=20); d.add_argument("--json", action="store_true")
    y = sub.add_parser("study", help="phiên ôn thẻ")
    y.add_argument("--level", type=int); y.add_argument("--skill"); y.add_argument("--new", type=int, default=10)
    y.add_argument("--random", type=int); y.add_argument("--shuffle", action="store_true", default=True)
    q = sub.add_parser("quiz", help="trắc nghiệm có giải thích")
    q.add_argument("--level", type=int); q.add_argument("--skill"); q.add_argument("-n", type=int, default=6)
    e = sub.add_parser("exam", help="thi thử bấm giờ")
    e.add_argument("-n", type=int, default=20); e.add_argument("-m", type=int, default=15)
    g = sub.add_parser("gaps", help="khoảng trống kiến thức")
    g.add_argument("--resolve"); g.add_argument("--json", action="store_true")
    x = sub.add_parser("export", help="xuất kiến thức / tiến bộ")
    x.add_argument("--md-file"); x.add_argument("--json-file")
    i = sub.add_parser("import", help="nhập tiến bộ"); i.add_argument("--file", required=True)
    r = sub.add_parser("reset", help="đặt lại tiến bộ"); r.add_argument("--yes", action="store_true")

    a = ap.parse_args()
    p = Path(a.state) if a.state else HERE / "state.json"
    st = load(p)
    fn = {"stats": lambda: cmd_stats(st, a), "due": lambda: cmd_due(st, a),
          "study": lambda: cmd_study(st, a, p), "quiz": lambda: cmd_quiz(st, a, p),
          "exam": lambda: cmd_exam(st, a, p), "gaps": lambda: cmd_gaps(st, a, p),
          "export": lambda: cmd_export(st, a, p), "import": lambda: cmd_import(st, a, p),
          "reset": lambda: cmd_reset(st, a, p)}[a.cmd]
    try:
        fn()
    except (EOFError, KeyboardInterrupt):
        save(p, st); print("\nĐã lưu phiên. Hẹn sếp lần sau.")
    finally:
        if a.cmd not in ("import", "reset"):
            save(p, st)


if __name__ == "__main__":
    main()
'''

VALIDATE_SRC = r'''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm định tính toàn vẹn gói skill web-nebula."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
fails = []


def ck(name, cond, detail=""):
    print(("ĐẠT      " if cond else "KHÔNG ĐẠT") + "  " + name + ((" — " + detail) if detail and not cond else ""))
    if not cond:
        fails.append(name)


d = json.loads((ROOT / "scripts" / "data.json").read_text(encoding="utf-8"))
ck("8 cấp", len(d["levels"]) == 8, str(len(d["levels"])))
ck("40 kỹ năng", len(d["skills"]) == 40, str(len(d["skills"])))
ck("80 flashcard", len(d["cards"]) == 80, str(len(d["cards"])))
ck("80 câu trắc nghiệm", len(d["questions"]) == 80, str(len(d["questions"])))
for key in ("levels", "skills", "cards", "questions"):
    ids = [x["id"] for x in d[key]]
    ck("id duy nhất: " + key, len(ids) == len(set(ids)))
sids = {s["id"] for s in d["skills"]}
lids = {l["id"] for l in d["levels"]}
ck("kỹ năng đủ 4 ý chính + code", all(len(s["points"]) == 4 and s["code"].strip() for s in d["skills"]))
ck("kỹ năng trỏ cấp hợp lệ", all(s["level"] in lids for s in d["skills"]))
ck("mỗi kỹ năng 2 thẻ", all(sum(1 for c in d["cards"] if c["skill"] == s["id"]) == 2 for s in d["skills"]))
ck("mỗi kỹ năng 2 câu", all(sum(1 for q in d["questions"] if q["skill"] == s["id"]) == 2 for s in d["skills"]))
ck("thẻ trỏ kỹ năng hợp lệ", all(c["skill"] in sids and c["front"].strip() and c["back"].strip() for c in d["cards"]))
ck("câu hỏi 4 đáp án, đáp án trong khoảng",
   all(len(q["options"]) == 4 and 0 <= q["answer"] <= 3 and q["explain"].strip() for q in d["questions"]))

sk = (ROOT / "SKILL.md").read_text(encoding="utf-8")
ck("SKILL.md có frontmatter", sk.startswith("---"))
fm = sk.split("---")[1] if sk.startswith("---") else ""
name = re.search(r"^name:\s*(.+)$", fm, re.M)
desc = re.search(r"^description:\s*(.+)$", fm, re.M)
ck("frontmatter name hợp lệ", bool(name) and name.group(1).strip() == "web-nebula" and len(name.group(1).strip()) <= 64)
ck("frontmatter description ≤ 1024 ký tự", bool(desc) and 0 < len(desc.group(1).strip()) <= 1024)
refs = set(re.findall(r"(?:references|scripts)/[A-Za-z0-9._-]+", sk))
missing = [r for r in refs if not (ROOT / r).exists()]
ck("mọi file SKILL.md tham chiếu đều tồn tại", not missing, ", ".join(missing))
ck("đủ 8 file cấp", len(list((ROOT / "references").glob("level-*.md"))) == 8)
for f in ("references/curriculum.md", "references/flashcards.md", "references/quiz-bank.md", "references/protocol.md", "README.md"):
    ck("có " + f, (ROOT / f).exists())
for f in ("scripts/srs.py", "scripts/validate.py"):
    src = (ROOT / f).read_text(encoding="utf-8")
    try:
        compile(src, f, "exec"); ok = True
    except SyntaxError as ex:
        ok = False; print("   ", ex)
    ck("biên dịch được " + f, ok)

print("\n%s  (%d mục không đạt)" % ("✅ GÓI HỢP LỆ" if not fails else "❌ GÓI LỖI", len(fails)))
sys.exit(1 if fails else 0)
'''

# ============================ DỰNG GÓI ============================
def build(outdir: Path, make_zip: bool):
    data = build_data()
    assert len(data["skills"]) == 40 and len(data["cards"]) == 80 and len(data["questions"]) == 80, "Dữ liệu gốc lệch số lượng"
    for q in data["questions"]:
        assert len(q["options"]) == 4 and 0 <= q["answer"] <= 3, "Câu hỏi lỗi: " + q["id"]
    files = {"SKILL.md": SKILL_MD, "README.md": README_MD,
             "references/curriculum.md": md_curriculum(data),
             "references/flashcards.md": md_flashcards(data),
             "references/quiz-bank.md": md_quiz(data),
             "references/protocol.md": PROTOCOL,
             "scripts/data.json": json.dumps(data, ensure_ascii=False, indent=1),
             "scripts/srs.py": SRS_SRC, "scripts/validate.py": VALIDATE_SRC}
    files.update(md_levels(data))
    for rel, content in files.items():
        f = outdir / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
    for rel in ("scripts/srs.py", "scripts/validate.py"):
        try:
            (outdir / rel).chmod(0o755)
        except Exception:
            pass
    print("📦 Đã dựng %s — %d file" % (outdir, len(files)))
    print("   8 cấp · 40 kỹ năng · 80 flashcard · 80 câu trắc nghiệm")
    if make_zip:
        zp = outdir.parent / (outdir.name + "-skill.zip")
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in sorted(files):
                z.write(outdir / rel, arcname=str(Path(outdir.name) / rel))
        print("🗜  %s (%.1f KB)" % (zp, zp.stat().st_size / 1024))
    print("\nKiểm định:  cd %s && python3 scripts/validate.py" % outdir.name)
    print("Bắt đầu học: python3 scripts/srs.py study --new 10")
    print("Cài Claude Code: cp -r %s .claude/skills/" % outdir.name)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Đóng gói skill WEB NEBULA")
    ap.add_argument("--out", default="web-nebula")
    ap.add_argument("--no-zip", action="store_true")
    args = ap.parse_args()
    build(Path(args.out).resolve(), not args.no_zip)
